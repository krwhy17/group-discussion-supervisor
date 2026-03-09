from ckiptagger import construct_dictionary
from ckiptagger import WS
import collections

# 分詞
class Segmentation():
    def get_segmentation(self , sentence):
        final = "123"
        try:
            ws = WS('/!PY/website/main/data/')
            word_sentence_list = ws([sentence])
            print('分詞')
            print(word_sentence_list[0])
            final = '/'.join(word_sentence_list[0])

        except Exception as e:
            final = str(e)
        
        return final

    # 畫圓餅圖
    def get_pie(self , sentence):
        words = ''
        counts = ''
        try:
            ws = WS('/!PY/website/main/data/')
            word_sentence_list = ws([sentence])
            print('畫圓餅圖')
            print(word_sentence_list[0])

            # 詞和出現次數
            c = collections.Counter(word_sentence_list[0])
            top_10 = c.most_common(10)
            words = [item[0] for item in top_10]
            counts = [item[1] for item in top_10]
            # 現在 words 列表包含詞彙，counts 列表包含相對應的出現次數
            print("詞彙：", words)
            print("出現次數：", counts)
            
        except Exception as e:
            print('發生錯誤')
            words = str(e)
        
        return words ,counts
        