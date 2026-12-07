import math

def scalar(vector1, vector2):
    return sum(vector1.multByVector(vector2))

class Vector2:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def multByVector(self,anotherVector2):
        return [self.x*anotherVector2.x,self.y*anotherVector2.y]

    def multByA(self,a):
        return self.x*a, self.y*a

    def get(self):
        return self.x,self.y

    def addVector(self, anotherVector2):
        return [self.x+anotherVector2.x,self.y+anotherVector2.y]
    def subVector(self, anotherVector2):
        return [self.x-anotherVector2.x,self.y-anotherVector2.y]

    def getWidth(self):
        return math.sqrt(self.x**2+self.y**2)

    def normalize(self):
        gw=self.getWidth()
        if gw>0:
            x=self.x/gw
            y=self.y/gw
            return [x,y]
        else:
            return [0,0]

class Vector3:
    def __init__(self,x,y,z):
        self.x=x
        self.y=y
        self.z=z

    def multByVector(self,anotherVector3):
        return [self.x*anotherVector3.x,self.y*anotherVector3.y,self.z*anotherVector3.z]

    def multByA(self,a):
        return self.x*a, self.y*a, self.z*a

    def get(self):
        return self.x,self.y,self.z

    def addVector(self, anotherVector3):
        return [self.x+anotherVector3.x,self.y+anotherVector3.y,self.z+anotherVector3.z]
    def subVector(self, anotherVector3):
        return [self.x-anotherVector3.x,self.y-anotherVector3.y,self.z-anotherVector3.z]

    def getWidth(self):
        return math.sqrt(self.x**2+self.y**2+self.z**2)

    def normalize(self):
        gw=self.getWidth()
        if gw>0:
            x=self.x/gw
            y=self.y/gw
            z=self.z/gw
            return [x,y,z]
        else:
            return [0,0,0]

class Vector4:
    def __init__(self,x,y,z,w):
        self.x=x
        self.y=y
        self.z=z
        self.w=w

    def multByVector(self,anotherVector4):
        return [self.x*anotherVector4.x,self.y*anotherVector4.y,self.z*anotherVector4.z,self.w*anotherVector4.w]

    def multByA(self,a):
        return self.x*a, self.y*a, self.z*a, self.w*a

    def get(self):
        return self.x,self.y,self.z,self.w

    def addVector(self, anotherVector4):
        return [self.x+anotherVector4.x,self.y+anotherVector4.y,self.z+anotherVector4.z,self.w+anotherVector4.w]
    def subVector(self, anotherVector4):
        return [self.x-anotherVector4.x,self.y-anotherVector4.y,self.z-anotherVector4.z,self.w-anotherVector4.w]

    def getWidth(self):
        return math.sqrt(self.x**2+self.y**2+self.z**2+self.w**2)

    def normalize(self):
        gw=self.getWidth()
        if gw>0:
            x=self.x/gw
            y=self.y/gw
            z=self.z/gw
            w=self.w/gw
            return [x,y,z,w]
        else:
            return [0,0,0,0]

class Matrix4x4:
    def __init__(self, vec4_1, vec4_2,vec4_3,vec4_4):
        self.vec4_1=Vector4(vec4_1[0],vec4_1[1],vec4_1[2],vec4_1[3])
        self.vec4_2=Vector4(vec4_2[0],vec4_2[1],vec4_2[2],vec4_2[3])
        self.vec4_3=Vector4(vec4_3[0],vec4_3[1],vec4_3[2],vec4_3[3])
        self.vec4_4=Vector4(vec4_4[0],vec4_4[1],vec4_4[2],vec4_4[3])

    def multByA(self,a):
        return self.vec4_1.multByA(a),self.vec4_2.multByA(a),self.vec4_3.multByA(a),self.vec4_4.multByA(a)

    def multMatrixByVector(self,vector4):
        x=scalar(self.vec4_1,vector4)
        y=scalar(self.vec4_2,vector4)
        z=scalar(self.vec4_3,vector4)
        w=scalar(self.vec4_4,vector4)
        return [x,y,z,w]

    def multMatrixByMatrix(self, anotherMatrix):
        col1=Vector4(anotherMatrix.vec4_1.x,anotherMatrix.vec4_2.x,anotherMatrix.vec4_3.x,anotherMatrix.vec4_4.x)
        col2=Vector4(anotherMatrix.vec4_1.y,anotherMatrix.vec4_2.y,anotherMatrix.vec4_3.y,anotherMatrix.vec4_4.y)
        col3=Vector4(anotherMatrix.vec4_1.z,anotherMatrix.vec4_2.z,anotherMatrix.vec4_3.z,anotherMatrix.vec4_4.z)
        col4=Vector4(anotherMatrix.vec4_1.w,anotherMatrix.vec4_2.w,anotherMatrix.vec4_3.w,anotherMatrix.vec4_4.w)
        answer=[]
        vecs=[self.vec4_1,self.vec4_2,self.vec4_3,self.vec4_4]
        for i in vecs:
            x=sum(i.multByVector(col1))
            y=sum(i.multByVector(col2))
            z=sum(i.multByVector(col3))
            w=sum(i.multByVector(col4))
            answer.append([x,y,z,w])
        return answer

print('Math engine in loaded')
