import pickle
import struct
import math
import re
import os

class MockObject:
    def __init__(self, *args, **kwargs):
        pass
    def __setstate__(self, state):
        self.__dict__['state'] = state
    def __getattr__(self, name):
        if name.startswith('__'):
            raise AttributeError()
        return MockObject()
    def __call__(self, *args, **kwargs):
        return MockObject()

def mock_reconstruct(*args):
    return MockObject(*args)

class PurePythonUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if 'numpy' in module or 'sklearn' in module or 'pandas' in module or 'scipy' in module:
            if name == '_reconstruct' or name == 'ndarray' or name == 'new_array':
                return mock_reconstruct
            return MockObject
        try:
            return super().find_class(module, name)
        except Exception:
            return MockObject

def load_sparse_matrix(mock_matrix):
    state = mock_matrix.__dict__['state']
    shape = state['_shape']
    
    indices_val = state['indices'].__dict__['state']
    indices_bytes = indices_val[4]
    indices = list(struct.unpack(f'<{len(indices_bytes)//4}i', indices_bytes))
    
    indptr_val = state['indptr'].__dict__['state']
    indptr_bytes = indptr_val[4]
    indptr = list(struct.unpack(f'<{len(indptr_bytes)//4}i', indptr_bytes))
    
    data_val = state['data'].__dict__['state']
    data_bytes = data_val[4]
    data = list(struct.unpack(f'<{len(data_bytes)//8}d', data_bytes))
    
    return {
        'shape': shape,
        'indices': indices,
        'indptr': indptr,
        'data': data
    }

def get_row_vector(matrix, row_idx):
    start = matrix['indptr'][row_idx]
    end = matrix['indptr'][row_idx+1]
    row_indices = matrix['indices'][start:end]
    row_data = matrix['data'][start:end]
    return {idx: val for idx, val in zip(row_indices, row_data)}

def tokenize(text):
    return re.findall(r'\b\w\w+\b', text.lower())

class PureTfidfVectorizer:
    def __init__(self, vocabulary, idf):
        self.vocabulary = vocabulary
        self.idf = idf
        
    def transform(self, text):
        tokens = tokenize(text)
        # count raw term frequencies (tf)
        tf = {}
        for t in tokens:
            if t in self.vocabulary:
                idx = self.vocabulary[t]
                tf[idx] = tf.get(idx, 0) + 1
        
        # compute tf-idf = tf * idf
        tfidf = {}
        for idx, count in tf.items():
            tfidf[idx] = count * self.idf[idx]
            
        # L2 normalization
        sum_sq = sum(val * val for val in tfidf.values())
        norm = math.sqrt(sum_sq)
        if norm > 0:
            for idx in tfidf:
                tfidf[idx] /= norm
                
        return tfidf

def dot_product(v1, v2):
    dot = 0.0
    for idx, val in v1.items():
        if idx in v2:
            dot += val * v2[idx]
    return dot

class EduSkillModel:
    def __init__(self, pickle_path):
        if not os.path.exists(pickle_path):
            raise FileNotFoundError(f"Model file not found at '{pickle_path}'")
            
        with open(pickle_path, 'rb') as f:
            data = PurePythonUnpickler(f).load()
            
        # Extract skill vectorizer
        sv = data['model']['skill_vectorizer']
        sv_vocab = sv.__dict__['state'].get('vocabulary_')
        sv_tfidf = sv.__dict__['state'].get('_tfidf')
        sv_idf_state = sv_tfidf.__dict__['state'].get('idf_').__dict__['state']
        sv_idf = list(struct.unpack(f'<{len(sv_idf_state[4])//8}d', sv_idf_state[4]))
        self.skill_vec = PureTfidfVectorizer(sv_vocab, sv_idf)
        
        # Extract career vectorizer
        cv = data['model']['career_vectorizer']
        cv_vocab = cv.__dict__['state'].get('vocabulary_')
        cv_tfidf = cv.__dict__['state'].get('_tfidf')
        cv_idf_state = cv_tfidf.__dict__['state'].get('idf_').__dict__['state']
        cv_idf = list(struct.unpack(f'<{len(cv_idf_state[4])//8}d', cv_idf_state[4]))
        self.career_vec = PureTfidfVectorizer(cv_vocab, cv_idf)
        
        # Extract sparse matrices
        self.skill_matrix = load_sparse_matrix(data['model']['skill_matrix'])
        self.career_matrix = load_sparse_matrix(data['model']['career_matrix'])
        
        # Model description metadata
        self.model_name = data.get('model_name', 'Weighted TF-IDF')
        self.precision_at_5 = data.get('precision_at_5', 89.71)

    def get_recommendations(self, career_goal, completed_skills, skills_catalog, w_career=0.8, w_skills=0.2):
        # Transform inputs into vectors
        q_career = self.career_vec.transform(career_goal)
        
        # Transform completed skills into a text representation
        completed_skills_str = " ".join(completed_skills) if completed_skills else ""
        q_skills = self.skill_vec.transform(completed_skills_str)
        
        recommendations = []
        
        # Loop through catalog and score each skill
        for i, skill in enumerate(skills_catalog):
            skill_name = skill['skill']
            
            # Check if skill is already completed
            if skill_name in completed_skills:
                continue
                
            row_skill_vec = get_row_vector(self.skill_matrix, i)
            row_career_vec = get_row_vector(self.career_matrix, i)
            
            # Compute cosine similarities
            sim_career = dot_product(q_career, row_career_vec)
            sim_skills = dot_product(q_skills, row_skill_vec)
            
            # Weighted score
            final_score = w_career * sim_career + w_skills * sim_skills
            
            recommendations.append({
                'skill_id': int(skill['skill_id']),
                'skill': skill_name,
                'category': skill['category'],
                'level': skill['level'],
                'prerequisite': skill['prerequisite'],
                'career_goal': skill['career_goal'],
                'description': skill['description'],
                'sim_career': sim_career,
                'sim_skills': sim_skills,
                'score': final_score
            })
            
        # Sort recommendations by score descending, then by skill_id ascending
        recommendations.sort(key=lambda x: (x['score'], -x['skill_id']), reverse=True)
        return recommendations
