from transformers import pipeline, AutoModelForTokenClassification, AutoTokenizer
model_path ="C:/Users/venky/Desktop/Projects/Clinic NER BOT/Saved_Models/ClinicalBERT-NER2 (6.8)"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForTokenClassification.from_pretrained(model_path)

NER_response = pipeline(
    "ner",
    model = model,
    tokenizer = tokenizer,
    aggregation_strategy = "simple"
)

def entity_extraction (text):
    raw = NER_response(text)
    ignore_words = ["Patient","Name","Age","Height","Weight","Temperature","Oxygen","Saturation","Heart","Rate","Blood","Pressure","Respiratory","Rate", "Hip","BSA","Waist","WHR","Chest","Expansion","Inspiration","Expiration",
    "Head","Chest","Mid","upper", "Arm" ,"Circumference","Arm","Span","USLS","Ratio","Pupil","Dilation","Random","Sugar","Single","Breath","Count","FBS","PPBS",
    "HbA1c","LDL","Neurological","Signs","old","bmi","pulse","is","sex","gender","muac","bp","consultant", "registration", "number","doctor","dr",'phone','number','doc','register','type', "group"]
    punctuation = [",",".","!",":",";","'",'"'," ","?","-","/","+"]
    Measure_list = ['cm','kg','mmhg','sec','mm','mg/dl', 'years','bpm','f','%','m²']
    ignore_lower = [w.lower() for w in ignore_words]

    clean_entities = []
    for i, ent in enumerate(raw):
        # to counter circumference problem 
        fifth_previous = raw[i-5]['word'].lower() if i-5< len(raw) else ''
        previous_previous = raw[i-2]['word'].lower() if i-2 < len(raw) else ''
        previous_word = raw[i-1]['word'].lower() if i-1< len(raw) else ''
        next_word = raw[i+1]['word'].lower()  if i+1 < len(raw) else ''
        next_next = raw[i+2]['word'].lower()  if i+2 < len(raw) else ''
        next_next_ent = raw[i+2] if i+2 < len(raw) else ''
        nd_next_ent = raw[i+1] if i+1 < len(raw) else ''
        
        if ent['word'].isdigit() and next_word in ["."]:
            ent['word'] = ent['word'] + "." + next_next
            raw.pop(i+2)

        if ent['word'].isdigit() and previous_word in ['##p', 'pressure']:
            if ent['word'].isdigit() and next_next.isdigit():
                ent['word'] = ent['word'] + "/" + next_next
                raw.pop(i+2)
        
        if ent['word'] in ["mg"]:
            ent['word'] = ent['word'] + "/" + next_next
            raw.pop(i+2)

# words that would be probelmatic in UNIT MAPPING
        if ent['word'].isdigit() and previous_word in ['height'] and next_word in['cm']:
            ent['entity_group'] = 'HEIGHT'
        if ent['word'].isdigit() and previous_word in ['expansion']:
            ent['entity_group'] = 'CHEST_EXP'
        if ent['word'].isdigit() and previous_word in ['inspiration']:
            ent['entity_group'] = 'INSP'
        if ent['word'].isdigit() and fifth_previous in ['chest']:
            ent['entity_group'] = 'CHEST_C'
        if ent['word'].isdigit() and fifth_previous in ['arm']:
            ent['entity_group'] = 'MUAC'
        if ent['word'].isdigit() and previous_word in ['sugar']:
            ent['entity_group'] = 'RBS'
        if ent['word'].isdigit() and previous_word in ['span']:
            ent['entity_group'] = 'ARM_SPAN'
        if ent['word'].isdigit() and previous_word in['##bs']:
            ent['entity_group'] = 'FBS'
        if ent['word'].isdigit() and previous_word in['##dl']:
            ent['entity_group'] = 'LDL'
        if ent['word'].isdigit() and previous_previous in['##ls']:
            ent['entity_group'] = 'USLS'
        if ent['word'].isdigit() and previous_previous in['heart']:
            ent['entity_group'] = 'HR'
        if ent['word'] in ['dr','doctor','doc'] and previous_previous in['consultant','doctor']:
            if next_word in ['.']:
                ent['word'] = ent['word'] + '.' + next_next
                ent['entity_group'] = 'C_NAME'
                raw.pop(i+2)
                k = i + 2  # because i+1 is '.'
                while k < len(raw) and (raw[k]['entity_group'] in ['NAME'] or raw[k]['word'].startswith('##')):
                    raw[k]['entity_group'] = 'C_NAME'
                    k += 1
            else:
                ent['word'] = ent['word'] + '.' + next_word
                ent['entity_group'] = 'C_NAME'
                raw.pop(i+1)
                l = i + 1  # because i+1 is '.'
                while l < len(raw) and (raw[l]['entity_group'] in ['NAME'] or raw[l]['word'].startswith('##')):
                    raw[l]['entity_group'] = 'C_NAME'
                    l += 1
        
        # phone number
        if ent['word'] in ['phone']:
            ph_num = ""
            m = i+1
            while m < len(raw) and raw[m]['word'] not in [",","."]:
                phtokens = raw[m]['word'].replace("##","")
                if any(c.isdigit() for c in phtokens):
                    ph_num += phtokens
                raw[m]['entity_group'] = "PH_NUM"
                m += 1
            i = m -1
        
        #blood group
        if previous_word in ['type','group']:
            ent['entity_group'] = None
            ent['entity_group'] = 'B_TYPE'
            blood_type = ent['word']
            lookahead = []
            a = i+1
            while a < len(raw) and raw[a]['word'] not in [',', '.']:
                lookahead.append(raw[a]['word'])
                a += 1
            for idx, token in enumerate(lookahead):
                if token in ['+','-']:
                    blood_type += token + 've'
                elif blood_type.upper() in ['A','B','O']:
                    blood_type += token + 've'
                elif blood_type.upper() in ['A','B'] and token == '1' and idx+ 1 < len(lookahead)[idx+1]in ['+','-']:
                    blood_type += token + lookahead[idx+1] + 've'
                    raw.pop(i+1)
                    break
                else:
                    break
            num_tokens_to_remove = len(blood_type) - len(ent['word'])
            for _ in range(num_tokens_to_remove):
                if i+1 < len(raw):
                    raw.pop(i+1)
                ent['word'] = blood_type

# Non problematic Word which don't have much intervening values 
        unit_map = {
            "years" : 'AGE',
            "year"  : 'AGE',
            "kg"    : 'WEIGHT',
            '##ory' : 'RR',
            'm²'    : 'BSA',
            'hip'   : 'HIP',
            '##ist' : 'WAIST',
            'head'  : 'HEAD_C',
            '##pira'    : 'EXP',
            'MUAC'      : 'MUAC',
            '##eath'    : 'SBC',
            'pp'        : 'PPBS',
            'mua'   : 'MUAC',
            'registration' : 'REG_NUM',
            'register'     : 'REG_NUM'
        }

        if ent['word'].isdigit():
            if next_word in unit_map:
                ent['entity_group'] = unit_map[next_word]
            elif previous_previous in unit_map:
                ent['entity_group'] = unit_map[previous_previous]
            elif fifth_previous in unit_map:
                ent['entity_group'] = unit_map[fifth_previous]


        #merging sub tokens into a single word or carrying on with new token
        if ent['word'].startswith("##") and clean_entities:
            clean_entities[-1]['word'] += ent['word'][2:]
            if clean_entities[-1]['word'].lower() in ignore_lower:
                clean_entities.pop()
        else:
            word_clean = ent['word'].replace("##", "")
            if word_clean.lower() in ignore_lower or word_clean in punctuation:
                continue

            if ent['word'].replace('.', '', 1).isdigit():
                if previous_word in ['##sa']:
                    value = float(ent['word'])
                    if 1.2 <= value <= 2.5:
                        ent['entity_group'] = 'BSA'

            if ent['word'].replace('.','',1).isdigit() and previous_word in ['##hr']:
                ent['entity_group'] = 'WHR'

            clean_entities.append({
                'entities' : ent['entity_group'],
                'word': word_clean,
                'score' : ent['score']
            })
    
    # making measures and values into single word
    j =0
    while j < len(clean_entities):
        if j + 1 < len(clean_entities) and clean_entities[j + 1]['word'] in Measure_list:
            clean_entities[j]['word'] = clean_entities[j]['word'] + " " + clean_entities[j+1]['word']
            clean_entities.pop(j+1)
        else:
            j+=1
    return clean_entities