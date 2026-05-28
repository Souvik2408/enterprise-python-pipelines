df = pd.read_csv(r"D:\analytics-projects\NetFlix\Spotify Youtube Dataset.csv")

class Song:
    def __init__(self,Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream):
        self.__Artist = Artist
        self.__Album = Album
        self.__Album_type = Album_type
        self.__Duration_ms = Duration_ms
        self.__Url_youtube = Url_youtube
        self.__Title = Title
        self.__Channel = Channel
        self.__Views = Views
        self.__Likes = Likes
        self.__Comments = Comments
        self.__Description = Description
        self.__Stream = Stream
    def get_Artist(self):
        return self.__Artist  
    def get_Album(self):
        return self.__Album 
    def get_Album_type(self):
        return self.__Album_type 
    def get_Duration_ms(self):
        return self.__Duration_ms 
    def get_Url_youtube(self):
        return self.__Url_youtube 
    def get_Title(self):
        return self.__Title 
    def get_Channel(self):
        return self.__Channel 
    def get_Views(self):
        return self.__Views 
    def get_Likes(self):
        return self.__Likes 
    def get_Comments(self):
        return self.__Comments 
    def get_Description(self):
        return self.__Description 
    def get_Stream(self):
        return self.__Stream
    def __str__(self):
        return(f"This {self.get_Artist()} has {self.get_Album()} as {self.get_Album_type()} with {self.get_Duration_ms()} in {self.get_Url_youtube()} as {self.get_Title()} in {self.get_Channel()} with {self.get_Views()} has {self.get_Likes()} and {self.get_Comments()} also has {self.get_Description()} is {self.get_Stream()}")
    def describe(self): 
        print(f"This {self.get_Artist()} has {self.get_Album()} as {self.get_Album_type()} with {self.get_Duration_ms()} in {self.get_Url_youtube()} as {self.get_Title()} in {self.get_Channel()} with {self.get_Views()} has {self.get_Likes()} and {self.get_Comments()} also has {self.get_Description()} is {self.get_Stream()}")
    @classmethod
    def from_row(cls,row):
        return cls(row['Artist'],row['Album'],row['Album_type'],row['Duration_ms'],row['Url_youtube'],row['Title'],row['Channel'],row['Views'],row['Likes'],row['Comments'],row['Description'],row['Stream'])
    @staticmethod
    def is_popular(views):
        if views >10000000:
           return "High popularity"
        elif views >1000000:
           return "Moderate popularity"
        elif views >100000:
           return "Low popularity"
        else: return False 
class Album(Song):
    def __init__(self,Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream):
        super().__init__(Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream)
    def describe(self):
        print(f"For Album This {self.get_Artist()} has {self.get_Album()} as {self.get_Album_type()} with {self.get_Duration_ms()} in {self.get_Url_youtube()} as {self.get_Title()} in {self.get_Channel()} with {self.get_Views()} has {self.get_Likes()} and {self.get_Comments()} also has {self.get_Description()} is {self.get_Stream()}")
class Single(Song):
    def __init__(self,Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream):
        super().__init__(Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream)
    def describe(self):    
        print(f"For Single This {self.get_Artist()} has {self.get_Album()} as {self.get_Album_type()} with {self.get_Duration_ms()} in {self.get_Url_youtube()} as {self.get_Title()} in {self.get_Channel()} with {self.get_Views()} has {self.get_Likes()} and {self.get_Comments()} also has {self.get_Description()} is {self.get_Stream()}")
class Compilation(Song):
    def __init__(self,Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream):
        super().__init__(Artist,Album,Album_type,Duration_ms,Url_youtube,Title,Channel,Views,Likes,Comments,Description,Stream)
    def describe(self):    
        print(f"For Compilation This {self.get_Artist()} has {self.get_Album()} as {self.get_Album_type()} with {self.get_Duration_ms()} in {self.get_Url_youtube()} as {self.get_Title()} in {self.get_Channel()} with {self.get_Views()} has {self.get_Likes()} and {self.get_Comments()} also has {self.get_Description()} is {self.get_Stream()}")

            