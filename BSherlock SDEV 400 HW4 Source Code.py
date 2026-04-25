import sys
import boto3
import botocore
from boto3.dynamodb.conditions import Key, Attr

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('CardInventory')
image_inventory = 'card.inventory.images'
extension = ".jpg"

def search_name(name_term):
    dynamodb = boto3.resource('dynamodb')
    card_table = dynamodb.Table('CardInventory')
    
    response = card_table.get_item(Key={"CardName": name_term})
    extract_name = response["Item"]["CardName"]
    extract_color = response["Item"]["Color"]
    extract_type = response["Item"]["CardType"]
    extract_rarity = response["Item"]["Rarity"]
    print(extract_name, extract_color, extract_type, extract_rarity)
    
def get_card_image(bucket_name, key):

    s3 = boto3.resource('s3')
    s3.Bucket(bucket_name).download_file(key, "Card Image.jpg")
    
def search_color(color_term):
    dynamodb = boto3.resource('dynamodb')
    card_table = dynamodb.Table('CardInventory')
    
    response = card_table.query(IndexName='Color-index', KeyConditionExpression=Key("Color").eq(color_term))
    
    extract_items = response["Items"]
    x = 0
    for i in extract_items:
        extract_dict = extract_items[x]
        extract_name = extract_dict["CardName"]
        extract_color = extract_dict["Color"]
        extract_type = extract_dict["CardType"]
        extract_rarity = extract_dict["Rarity"]
        print(extract_name, extract_color, extract_type, extract_rarity)
        x+=1

def search_type(type_term):
    dynamodb = boto3.resource('dynamodb')
    card_table = dynamodb.Table('CardInventory')
    
    response = card_table.query(IndexName='CardType-index', KeyConditionExpression=Key("CardType").eq(type_term))
    
    extract_items = response["Items"]
    x = 0
    for i in extract_items:
        extract_dict = extract_items[x]
        extract_name = extract_dict["CardName"]
        extract_color = extract_dict["Color"]
        extract_type = extract_dict["CardType"]
        extract_rarity = extract_dict["Rarity"]
        print(extract_name, extract_color, extract_type, extract_rarity)
        x+=1

def search_rarity(rarity_term):
    dynamodb = boto3.resource('dynamodb')
    card_table = dynamodb.Table('CardInventory')
    
    response = card_table.query(IndexName='Rarity-index', KeyConditionExpression=Key("Rarity").eq(rarity_term))
    
    extract_items = response["Items"]
    x = 0
    for i in extract_items:
        extract_dict = extract_items[x]
        extract_name = extract_dict["CardName"]
        extract_color = extract_dict["Color"]
        extract_type = extract_dict["CardType"]
        extract_rarity = extract_dict["Rarity"]
        print(extract_name, extract_color, extract_type, extract_rarity)
        x+=1


print(
    "Welcome to our Magic the Gathering trading card inventory system."
    "\nPlease select from the following options:"
    "\n1. Search by card name."
    "\n2. Search by card color."
    "\n3. Search by card type."
    "\n4. Search by card rarity."
    "\n5. Retrieve card image."
    "\n6. Exit."
)

user_field = input("Please enter your selection: ")

if user_field == "1":
    user_card_name = input('Enter Card Name: ')
    search_name(user_card_name)

elif user_field == "2":
    user_card_color = input('Enter Color: ')
    search_color(user_card_color)

elif user_field == "3":
    user_card_type = input('Enter Type: ')
    search_type(user_card_type)
    
elif user_field == "4":
    user_card_rarity = input('Enter Rarity: ')
    search_rarity(user_card_rarity)

elif user_field == "5":
    user_card_name = input('Enter Card Name: ')
    search_term = user_card_name + extension
    get_card_image(image_inventory, search_term)
    print("Image downloaded!")

elif user_field == "6":
    print("Thank you for playing. Have a nice day!")