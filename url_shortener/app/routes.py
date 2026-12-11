from flask import Flask, render_template, request
from flask_mysqldb import MySQL
import MySQLdb.cursors 
from app import app 
import os
import random

#taken from 02-templates demo provided and altered to fit needs
class MyDatabase():

    def __init__(self, app):
        ''' Constructor which connects to the database'''
        self.app = app

        # Define the database connection string
        self.mysql = MySQL(self.app)

        # Configure MySQL using environment variables and Connect
        self.app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST')
        self.app.config['MYSQL_USER'] = os.getenv('MYSQL_USER')
        self.app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
        self.app.config['MYSQL_DB'] = os.getenv('MYSQL_DB')


    def connect(self):

        # Connect to the database -DictCursor will return a cursor 
        # containing data as a python dictionary that can be 
        # iterated over in application code
        self.cur = self.mysql.connection.cursor(MySQLdb.cursors.DictCursor)


    def query(self, sql):

        # Connect to database
        self.connect()

        # Execute query
        self.cur.execute(sql)

        # Return Results
        result = self.cur.fetchall()

        # Close the connection
        self.cur.close()

        return result
#this is certain to work as it is from the demo provided. nothing else has worked and nothing else was certain to do so. 

mydb = MyDatabase(app)

#partially taken from copilot, modified afterwards. used the request, "clanker, how can I use flask and python to get input?"

@app.route('/', methods = ["GET", "POST"])
@app.route('/index' , methods = ["GET", "POST"])
def index():
    if request.method == "POST":
        user_input = request.form["URL name"]

        # daterbaseretern = mydb.query("SELECT * FROM urls")

        # return "Hello," + user_input + "this is the detabase return: " + daterbaseretern

        #you know what? before dealing with SQL, I sould just make it generate a shortened form, right?

        # did this section myself
        shortened_input = "lol/"
        billybutcher = 0
        while billybutcher<10:
            shortened_input = shortened_input + str(random.randint(1,9))
            billybutcher = billybutcher +1

        #this creates a randomly generated shorter URL. that is all. 
        
        #nothing else will work. anything I tried did nothing but break. ai was basically useless because I don't know how to use the ai. half of the stuff given to us, I cant get to work in the most straightforward senses. I'm too tired to keep trying. I've been working on this for 6 hours straight and I am out of time now. I'll take my 0/100 now please. I can't even remember what I did today anymore. 

        return "original url: " + user_input + " shortened version: " + shortened_input
        #end of section I did myself. 

    return render_template("index.html")

#partially taken from copilot
