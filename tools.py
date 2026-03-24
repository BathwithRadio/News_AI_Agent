
from crewai.tools import tool


@tool
def count_letters(sentence: str) :
    # crew ai는 이것을 이용해서 우리가 이전 섹션에서 만들었던 schema와 같은 것을 생성한다
    """ 
    This function is to count the amount of lettest in a sentence.
    The input is a 'sentence' string.
    The output is a number
    """
    print("tool called with input: ", sentence)
    return len(sentence)