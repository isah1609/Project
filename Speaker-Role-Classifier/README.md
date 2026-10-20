This folder is for the project named Speaker-Role-Classifier.

We trained an AI to classify speakers as either callers or paramedics, utilizing a real-world emergency call dataset from Seoul, South Korea.

For the training dataset, only the Seoul region data from AI-Hub's "Emergency Voice/Sound (Advanced) - 119 Intelligent Emergency Call Speech Recognition Data" was used.

https://www.aihub.or.kr/aihubdata/data/view.do?pageIndex=1&currMenu=115&topMenu=100&srchOptnCnd=OPTNCND001&searchKeyword=%EC%9C%84%EA%B8%89%EC%83%81%ED%99%A9+%EC%9D%8C%EC%84%B1%2F%EC%9D%8C%ED%96%A5+%28%EA%B3%A0%EB%8F%84%ED%99%94%29++-+119+%EC%A7%80%EB%8A%A5%ED%98%95+%EC%8B%A0%EA%B3%A0%EC%A0%91%EC%88%98+%EC%9D%8C%EC%84%B1+%EC%9D%B8%EC%8B%9D+%EB%8D%B0%EC%9D%B4%ED%84%B0&srchDetailCnd=DETAILCND001&srchOrder=ORDER001&srchPagePer=20&aihubDataSe=data&dataSetSn=71768

If you want to check the execution results, download the data from the link above. * Note: wav and json files must be paired.

Number of data used : Train data : 29,200 / Validation data : 3,640

inference.py: Executable file

model.py: Imported in inference.py, containing the model definition and inference pipeline code

wavlm-base-plus folder: This folder contains the base model files used for training

weights.pt: Trained weights file

sample.ipynb: Code to compare the performance of various preprocessing combinations, using a randomly sampled subset of the dataset

full.ipynb: Final training code

Execution Command:

python inference.py --audio_dir {wav folder} --label_dir {json folder} --ckpt_path {checkpoint file} --output ./outputs/result.csv 

* Enter the actual path in { }

Recommendations:

It is recommended to place the dataset to be inferred and the files in this folder together in the same directory before execution.

Before running, ensure that the file locations match the paths specified in the code, and that the paths in the execution command are correct.

Make sure to install the required libraries before running the script.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

이 프로젝트는 화자 구분을 위한 AI 학습입니다.

서울(대한민국)의 실제 응급 전화 데이터를 활용해 화자를 신고자 또는 구급대원으로 분류하는 AI를 학습시켰습니다.

학습을 위한 데이터셋은 AI-hub “위급상황 음성/음향 (고도화) - 119 지능형 신고접수 음성 인식 데이터에서 서울 지역만 사용했습니다.

https://www.aihub.or.kr/aihubdata/data/view.do?pageIndex=1&currMenu=115&topMenu=100&srchOptnCnd=OPTNCND001&searchKeyword=%EC%9C%84%EA%B8%89%EC%83%81%ED%99%A9+%EC%9D%8C%EC%84%B1%2F%EC%9D%8C%ED%96%A5+%28%EA%B3%A0%EB%8F%84%ED%99%94%29++-+119+%EC%A7%80%EB%8A%A5%ED%98%95+%EC%8B%A0%EA%B3%A0%EC%A0%91%EC%88%98+%EC%9D%8C%EC%84%B1+%EC%9D%B8%EC%8B%9D+%EB%8D%B0%EC%9D%B4%ED%84%B0&srchDetailCnd=DETAILCND001&srchOrder=ORDER001&srchPagePer=20&aihubDataSe=data&dataSetSn=71768

실행결과를 확인하고 싶다면 위의 링크에서 데이터를 다운받으세요. * 주의사항 : wav, json은 반드시 쌍을 이루어야 합니다.

사용한 데이터 개수 : 학습 데이터 : 29,200 / 검증 데이터 : 3,640

inference.py: 실행파일입니다.

model.py : inference.py에서 import하며 모델 정의와 추론 파이프라인 코드가 포함된 파일입니다.

wavlm-base-plus folder: 학습에 사용되는 base 모델 파일들이 들어 있습니다.

weights.pt: 학습된 가중치 파일입니다.

sample.ipynb: 여러 전처리 조합의 성능을 비교하기 위한 코드이며 전체 데이터에서 랜덤 추출하여 일부만 사용하였습니다.

full.ipynb: 최종 학습 코드입니다.

실행 명령어:

python inference.py --audio_dir {wav folder} --label_dir {json folder} --ckpt_path {checkpoint file} --output ./outputs/ result.csv  

* { }에 실제 경로 입력

권장 사항:

추론할 데이터셋과 파일들을 실행 전에 같은 디렉터리에 함께 넣는 것을 권장합니다.

실행하기 전에 파일 위치가 코드에 지정된 경로와 일치하는지, 실행 명령어의 경로가 올바른지 확인하세요.

스크립트를 실행하기 전에 필요한 라이브러리를 설치하세요.





