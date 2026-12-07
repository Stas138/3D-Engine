import math
from mathEngine3D import *

clean_matrix=Matrix4x4(
            [1,0,0,0],
            [0,1,0,0],
            [0,0,1,0],
            [0,0,0,1]
        )

class Object3D:
    def __init__(self):
        self.points=[]
        self.poligons=[]
        self.world_matrix=clean_matrix
        self.position_matrix=clean_matrix
        self.rotation_matrix=clean_matrix
        self.scale_matrix=clean_matrix
        self.global_points=[]
        self.poligons_shades=[]

    def load_3d_model(self, path):
        pass # майбутнє завантаження .obj

    def manual_pointing(self, points_list): # [(x,y,z),(x,y,z)...]
        self.points=[]
        for p in points_list:
            self.points.append(Vector4(p[0],p[1],p[2],1))

    def convex_hull(self):
        pass # haha, theres northing here)

    def manual_poligon_setting(self, poligon_list): # [(point id, point in, point id)...]
        self.poligons=poligon_list

    def set_position(self,x,y,z):
        self.position_matrix=Matrix4x4(
            [1,0,0,x],
            [0,1,0,y],
            [0,0,1,z],
            [0,0,0,1])

    def set_rotation(self,x,y,z):
        x=math.radians(x)
        y=math.radians(y)
        z=math.radians(z)
        Rx=Matrix4x4([1,0,0,0],
                     [0,math.cos(x),-math.sin(x),0],
                     [0,math.sin(x),math.cos(x),0],
                     [0,0,0,1])

        Ry=Matrix4x4([math.cos(y),0,math.sin(y),0],
                     [0,1,0,0],
                     [-math.sin(y),0,math.cos(y),0],
                     [0,0,0,1])

        Rz=Matrix4x4([math.cos(z),-math.sin(z),0,0],
                     [math.sin(z),math.cos(z),0,0],
                     [0,0,1,0],
                     [0,0,0,1])

        Ryx=Matrix4x4(*Ry.multMatrixByMatrix(Rx))
        self.rotation_matrix=Matrix4x4(*Rz.multMatrixByMatrix(Ryx))

    def set_scale(self,x,y,z):
        self.scale_matrix = Matrix4x4(
            [x, 0, 0, 0],
            [0, y, 0, 0],
            [0, 0, z, 0],
            [0, 0, 0, 1])

    def update(self):
        temp = Matrix4x4(*self.rotation_matrix.multMatrixByMatrix(self.scale_matrix))
        self.world_matrix = Matrix4x4(*self.position_matrix.multMatrixByMatrix(temp))

        self.global_points=[]
        for point in self.points:
            p2=Vector4(*self.world_matrix.multMatrixByVector(point))
            self.global_points.append(p2)

class Camera:
    def __init__(self,aspect=800/600):
        self.aspect=aspect
        self.FOV=90
        self.near=0.1
        self.far=1000
        self.view_matrix=clean_matrix
        self.position_matrix=clean_matrix
        self.rotation_matrix=clean_matrix

    def set_position(self,x,y,z):
        self.position_matrix=Matrix4x4(
            [1,0,0,-x],
            [0,1,0,-y],
            [0,0,1,-z],
            [0,0,0,1])

    def set_rotation(self,x,y,z):
        x=-math.radians(x)
        y=-math.radians(y)
        z=-math.radians(z)
        Rx=Matrix4x4([1,0,0,0],
                     [0,math.cos(x),-math.sin(x),0],
                     [0,math.sin(x),math.cos(x),0],
                     [0,0,0,1])

        Ry=Matrix4x4([math.cos(y),0,math.sin(y),0],
                     [0,1,0,0],
                     [-math.sin(y),0,math.cos(y),0],
                     [0,0,0,1])

        Rz=Matrix4x4([math.cos(z),-math.sin(z),0,0],
                     [math.sin(z),math.cos(z),0,0],
                     [0,0,1,0],
                     [0,0,0,1])

        Rzy = Matrix4x4(*Ry.multMatrixByMatrix(Rz))
        self.rotation_matrix = Matrix4x4(*Rx.multMatrixByMatrix(Rzy))

    def update_matrix(self):
        self.view_matrix = Matrix4x4(
            *self.rotation_matrix.multMatrixByMatrix(self.position_matrix)
        )
        f=1/math.tan(math.radians(self.FOV/2))
        A = (self.far + self.near) / (self.far - self.near)
        B = -(2 * self.far * self.near) / (self.far - self.near)

        self.P=Matrix4x4([f/self.aspect,0,0,0],
                    [0,0,f,0],
                    [0,-A,0,B],
                    [0,-1,0,0])

    def NDC(self, figures):
        self.projected_points = {}
        for fig in figures:
            self.projected_points[fig] = []
            for p in self.clipped_points[fig]:
                temp = Vector4(*self.P.multMatrixByVector(p))
                x = temp.x / temp.w
                y = temp.y / temp.w
                z = temp.z / temp.w
                self.projected_points[fig].append(Vector4(x, y, z, 1))

    def to_screen_space(self,W,H):
        self.aspect=W/H
        self.screen_points={}
        for fig in self.projected_points:
            self.screen_points[fig]=[]
            for point in self.projected_points[fig]:
                x,y=point.x,point.y
                sx=((x+1)/2)*W
                sy=((1-y)/2)*H
                self.screen_points[fig].append((sx,sy,point.z))

    def get_intersection(self, A, B, near):
        t = (-near - A.y) / (B.y - A.y)

        x = A.x + t * (B.x - A.x)
        y = -near
        z = A.z + t * (B.z - A.z)

        return Vector4(x, y, z, 1)

    def clipping(self, figures):
        self.clipped_points = {}
        self.clipped_polygons = {}
        self.clipped_polygon_sources = {}

        # Межі видимості камери
        tan_v = math.tan(math.radians(self.FOV / 2))
        tan_h = tan_v * self.aspect

        # Для кожної площини: (a, b, c, d)
        # Точка всередині, якщо ax + by + cz + d >= 0
        planes = [
            (0, -1, 0, -self.near),  # Near
            (0, 1, 0, self.far),  # Far
            (1, -tan_h, 0, 0),  # Left
            (-1, -tan_h, 0, 0),  # Right
            (0, -tan_v, 1, 0),  # Bottom
            (0, -tan_v, -1, 0)  # Top
        ]

        def distance(point, plane):
            a, b, c, d = plane
            return a * point.x + b * point.y + c * point.z + d

        def intersection(A, B, dA, dB):
            t = dA / (dA - dB)

            return Vector4(
                A.x + t * (B.x - A.x),
                A.y + t * (B.y - A.y),
                A.z + t * (B.z - A.z),
                1
            )

        def add_unique(points, point):
            if not points:
                points.append(point)
                return

            last = points[-1]

            if (
                    abs(last.x - point.x) > 1e-9 or
                    abs(last.y - point.y) > 1e-9 or
                    abs(last.z - point.z) > 1e-9
            ):
                points.append(point)

        for fig in figures:
            self.clipped_points[fig] = []
            self.clipped_polygons[fig] = []
            self.clipped_polygon_sources[fig] = []

            # Перехід у координати камери
            view_points = []

            for point in fig.global_points:
                p = Vector4(
                    *self.view_matrix.multMatrixByVector(point)
                )
                view_points.append(p)

            for pol_index, pol in enumerate(fig.poligons):
                result = [view_points[i] for i in pol]

                # Обрізання по всіх шести площинах
                for plane in planes:
                    if not result:
                        break

                    clipped = []

                    for i in range(len(result)):
                        A = result[i - 1]
                        B = result[i]

                        dA = distance(A, plane)
                        dB = distance(B, plane)

                        A_inside = dA >= 0
                        B_inside = dB >= 0

                        if A_inside and B_inside:
                            add_unique(clipped, B)

                        elif A_inside and not B_inside:
                            point = intersection(A, B, dA, dB)
                            add_unique(clipped, point)

                        elif not A_inside and B_inside:
                            point = intersection(A, B, dA, dB)
                            add_unique(clipped, point)
                            add_unique(clipped, B)

                    # Прибираємо повтор останньої вершини
                    if len(clipped) > 1:
                        first = clipped[0]
                        last = clipped[-1]

                        if (
                                abs(first.x - last.x) <= 1e-9 and
                                abs(first.y - last.y) <= 1e-9 and
                                abs(first.z - last.z) <= 1e-9
                        ):
                            clipped.pop()

                    result = clipped

                if len(result) < 3:
                    continue

                # Зберігаємо вершини
                start = len(self.clipped_points[fig])
                self.clipped_points[fig].extend(result)

                # Розбиваємо полігон на трикутники
                for i in range(1, len(result) - 1):
                    self.clipped_polygons[fig].append(
                        (start, start + i, start + i + 1)
                    )

                    self.clipped_polygon_sources[fig].append(pol_index)

    def update(self,figures,W,H):
        self.aspect=W/H
        for fig in figures:
            fig.update()
        self.update_matrix()

        self.clipping(figures)
        self.NDC(figures)
        self.to_screen_space(W, H)

    def basic_shader(self,figures,light):
        for fig in figures:
            poligons=fig.poligons
            fig.poligons_shades=[]
            for pol in poligons:
                p1,p2,p3=fig.global_points[pol[0]],fig.global_points[pol[1]],fig.global_points[pol[2]]
                AB = Vector3(*p2.subVector(p1)[:3])
                AC = Vector3(*p3.subVector(p1)[:3])
                nx = AB.y * AC.z - AB.z * AC.y
                ny = AB.z * AC.x - AB.x * AC.z
                nz = AB.x * AC.y - AB.y * AC.x
                N = Vector3(*Vector3(nx, ny, nz).normalize())
                diffuse = max(0, -scalar(N, light.angle))
                I = 0.15 + 0.85 * diffuse * light.power
                I = min(1, I)
                fig.poligons_shades.append(I)

    def backface_culling(self, figures):
        visible_polygons = {}

        for fig in figures:
            visible_polygons[fig] = []

            for i, pol in enumerate(fig.poligons):
                p1, p2, p3 = [fig.global_points[j] for j in pol]

                AB = Vector3(*p2.subVector(p1)[:3])
                AC = Vector3(*p3.subVector(p1)[:3])

                nx = AB.y * AC.z - AB.z * AC.y
                ny = AB.z * AC.x - AB.x * AC.z
                nz = AB.x * AC.y - AB.y * AC.x

                N = Vector3(*Vector3(nx, ny, nz).normalize())

                # Центр трикутника
                center = Vector3(
                    (p1.x + p2.x + p3.x) / 3,
                    (p1.y + p2.y + p3.y) / 3,
                    (p1.z + p2.z + p3.z) / 3
                )

                # Напрямок від грані до камери
                V = Vector3(
                    -camera.position_matrix.vec4_1.w - center.x,
                    -camera.position_matrix.vec4_2.w - center.y,
                    -camera.position_matrix.vec4_3.w - center.z
                )

                if scalar(N, V) > 0:
                    visible_polygons[fig].append(i)

        return visible_polygons

class dirLight:
    def __init__(self,angle,power=1):
        self.power=power
        self.angle=Vector3(*Vector3(*angle).normalize())


def draw_triangle_zbuffer(surface, depth_buffer, p1, p2, p3, color, W, H):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    x3, y3, z3 = p3

    # Межі трикутника на екрані
    min_x = max(0, int(min(x1, x2, x3)))
    max_x = min(W - 1, int(max(x1, x2, x3)) + 1)
    min_y = max(0, int(min(y1, y2, y3)))
    max_y = min(H - 1, int(max(y1, y2, y3)) + 1)

    # Площа трикутника
    denominator = (
        (y2 - y3) * (x1 - x3) +
        (x3 - x2) * (y1 - y3)
    )
    if abs(denominator) < 1e-9:
        return

    # Перевіряємо кожен піксель у межах трикутника
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            px = x + 0.5
            py = y + 0.5

            # Барицентричні координати
            w1 = (
                (y2 - y3) * (px - x3) +
                (x3 - x2) * (py - y3)
            ) / denominator

            w2 = (
                (y3 - y1) * (px - x3) +
                (x1 - x3) * (py - y3)
            ) / denominator
            w3 = 1 - w1 - w2

            # Піксель знаходиться всередині трикутника?
            if w1 < 0 or w2 < 0 or w3 < 0:
                continue

            # Інтерполюємо глибину
            z = w1 * z1 + w2 * z2 + w3 * z3

            # Перевірка Z-buffer
            if z < depth_buffer[y][x]:
                depth_buffer[y][x] = z
                surface.set_at((x, y), color)

cube=Object3D()

cube.manual_pointing([
    (-1, -1, -1), # 0 — низ, зад, ліво
    ( 1, -1, -1), # 1 — низ, зад, право
    ( 1,  1, -1), # 2 — низ, перед, право
    (-1,  1, -1), # 3 — низ, перед, ліво

    (-1, -1,  1), # 4 — верх, зад, ліво
    ( 1, -1,  1), # 5 — верх, зад, право
    ( 1,  1,  1), # 6 — верх, перед, право
    (-1,  1,  1), # 7 — верх, перед, ліво
])

cube.manual_poligon_setting([
    # Нижня грань
    (0, 2, 1),
    (0, 3, 2),

    # Верхня грань
    (4, 5, 6),
    (4, 6, 7),

    # Задня грань
    (0, 1, 5),
    (0, 5, 4),

    # Передня грань
    (3, 6, 2),
    (3, 7, 6),

    # Ліва грань
    (0, 4, 7),
    (0, 7, 3),

    # Права грань
    (1, 2, 6),
    (1, 6, 5),
])

camera = Camera()
camera.set_position(0,5,0)