# <<문자열 자료형>> 

#큰 따옴표로 문자열 둘러싸기
"hello would"

#작은 따옴표로 문자열 둘러싸기
'hello would'

#큰 따옴표 3개써서 문자열 둘러싸기
"""life is short, you need fython"""

#작은 따옴표 3개 써서 문자열 둘러싸기
'''life is short, you need fython'''

#문자열에 작은따옴표 포함하기. 안에 작은 따옴표가 있기 때문에 바깥은 큰
#따옴표로 작성했다.
food = "python's favorite food is perl"
food

#큰 따옴표로 문자열 둘러싸기
"hello would"


#역슬래시를 이용해 작은따옴표 포함하기
'python\'s favorite food is perl'

#역슬래시를 이용해 큰 따옴표 포함하기
"\"python is very easy.\"he sad."

#줄바꾸기를 위해 이스케이프코드 \n을 삽입환다.
multiline = "life is too short,\nyou need python"

#\n은 단점이많아 따옴표 3개로 대체한다.
multiline = '''
Life is short's
you need python
'''

#문자열 더하기
head = "life is short, "
tair = "you need python"
head + tair

#문자열 곱하기
'head' * 3

#문자열 곱하기 응용
("=" * 50)
('hello world')
("=" * 50)

#문자열 길이 구하기 len()함수를 이용. 변수를 넣는다. 따옴표는 세지않는다.
a = "life is too short"
len(a)

#인덱싱은 무언가"가리킨다" 슬라이싱은 무엇인가 잘라낸다.라는 의미다.
#@@파이썬은 숫자를 0부터 센다@@
#L i f e i s s h o r t , y o u n e e d p y t h o n  이 있다면
#0 1 2 3 4 5 6 7 8 9...순서가 매겨진다.
a = "Life is short, you need python"
a[3]#이 코드를 실행하면 a변수에있는 요소의 문자중 4번쨰 e를 뽑아온다.
    #파이썬은 숫자를 0부터 센다. -0은 0과 값이 같아서 L이 출력된다.

#슬라이싱은 무언가 잘라낸다. 라는 뜻이다.
#"Life is short, you need python" 에서
# "Life is short"만 가져올 수 있다.
#문자열에서 공백도 문자로 취급된다.
a = "life is too short, you need python"
a[0:4]
"Life"
#a[6:]한쪽을 비우면 그쪽 문자열 끝까지 뽑아낸다. [:6]도 마찬가지다.
#a[:]양쪽을 비우면 양쪽 끝까지 뽑아낸다.
#a[19:-7] 슬라이싱,인덱싱에서도 -를 사용할 수 있다.
#이때도a[-7은 맨끝이라 포함되지 않는다.]

#슬라이싱으로 자주 사용하는 기법중 하나다.
#a[8]을 쓰지않고 a[8:]이 8을 포함해서 8을 기준으로 나눌 수 있다.
a = "20230331rainy"
date = a[:8]
wheather = a[8:]
date
'20230331'
wheather
'rainy'

#pithon단어에서python으로 'i'를 'y'로 바꾸려면 i를뺀 나머지 p와 thon을 
#슬라이싱해 더해주면된다.
a = "pithon"
"a[:1]"
'p'
a[2:]
'thon'
a[:1] + 'y' + a[2:]
'python'

# 문자 포맷팅 따라하기
"i eat %d apples." % 3
#결과값은 %d자리에 3이 대입한다. %d를 문자열 포맷 이라고 부른다.
#문자로 %s, %로 가능하다. 주의사항으로 이스케이프코드랑 헷갈리지말자.
"i eat %s apples" %"five"
#변수를 사용해 값을 나타낼수도 있다. 나오는 값은 같다.
#실행하면 %d 자리에 숫자값 5가 나타난다.
#2개이상의 값을 넣고싶을떄는 변수를 만들고 %d %s를 알맞게 넣고 마지막에 %(변수, 변수)순서대로 넣어주면 된다.
# 여기서 %s가 넣을수 있는 값은 어떤 형태든 변환해 넣을 수 있다.정수, 소수, 문자등등..
name = 5
"i eat %d apples" %name

#%d를 사용할떄 %를 문자로 입력하고 싶을때는 %%를 써준다. 
"error is %98%%"
#아래와 같이 98뒤에 %가 문자로 들어간걸 볼수있다. 이때도 마지막에 % 98(값)을 넣어줘야한다.
"error is 98%" % 98

#  포맷코드 숫자와 함께 사용.
#정렬과 공백
"%10s" % "hi"
#hi를 포함해 10칸만큼 오른쪽으로 정렬하고 그앞은 공백으로 남겨둔다.
"        hi"
#왼쪽 정렬은 반대로 -를 넣어주면 된다.
"%-10s" "jane" % "hi"
#hi포함 10칸 왼쪽으로 정렬하고 남은칸은 공백으로 남겨둔다.
#여기서 'jain은 10칸밖에있어 적용되지않았다'.
"hi        jain"
#소수점은 %f로 표현한다.
#0.4의 4는 4자리까지 나타내겠다는 말이다.
"%0.4f 3.4213245235"
"3.4213"
#정렬을 하고싶다면 소수점앞의 정수를 채워주면 그 칸만큼 쓸 수 있다.
#아래처럼 .4 앞에 10을  채워 10.4가 되면 오른쪽으로 문자포함 10칸 정렬해주고 -는 반대다.
"%10.4f 3.4213245235"
"      3.4213"
##format 함수를 사용한 포매팅
"i eat {0} apples".format(3)
#{0}에 마지막에있는 .format(3)포맷함수 값이 들어가
" i eat {3} apples"
#문자열 바로대입하기
number = 3
"i eat {0} apples".format(number)



#여기에 <자료형 문자열 f.문자열 포멧팅부터 문자열 내장함수까지 작성>