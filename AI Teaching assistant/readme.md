#how to use this RAG project on your data

#step1 - collect your videos
move all your video files to the video editors

#step2 - convert to mp3
convert all the video films to mp3 by running "video to mp3"

#step3 - convert mp3 to json
convert all the mp3 files to json by running "mp3 to json"

#step4 - convert the json files to vectors
use the file "preprocessed json" to convert the json files to a dataframe with embeddings and save it as a joblib pickle

#step5 - Prompt generation and feeling to LLM
real the joblib file and load it into the memory.Then create a relevant prompt and feed it to the LLM