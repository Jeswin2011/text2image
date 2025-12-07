import requests
from config import HF_API_KEY
from PIL import Image
from io import BytesIO

def generate_image(prompt):
    api_url="https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"inputs":prompt, "options":{"negative_prompt":"ugly,blurry","guidance_scale":7.5}}
    response=requests.post(api_url,headers=headers,json=payload)

    if response.status_code==200:
        image=Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception("ERROR")

def main():
    print("Welcome to text to image generator")
    print("If you wish to quit, type exit")
    while True:
        user_input=input("please enter image descrisption to generate image").strip()
        if user_input.lower()=="exit":
            break

        try:
            print("generating image")
            image=generate_image(user_input)
            image.show()
            save_option=input("Do you want to save image yes/no").strip().lower()
            if save_option=="yes":
                file_name=input("enter name for the image wuthout extension").strip()
                image.save(f"{file_name}.png")
                print("image saved with file name", file_name, ".png")
        except Exception as e:
            print("error: ",e)

if __name__=="__main__":
    main()