import pygame
import os
import math
import track


class Car:
    def __init__(self, x ,y):
        self.x = x
        self.y = y

        self.angle = 0
        self.speed = 0
        self.acceleration_rate = 0.1

        self.max_speed = 6.5

        self.original_car_image = pygame.image.load(os.path.join("assets" , "car_image.png")).convert_alpha()
        self.original_car_image = pygame.transform.scale(self.original_car_image, (65,80))
        self.rotated_car_image = self.original_car_image

        self.sensor_distances = [0, 0, 0]


    def draw(self, screen):
        self.rotated_car_image = pygame.transform.rotate(self.original_car_image, self.angle)
        self.rect = self.rotated_car_image.get_rect(center=(self.x, self.y))
        screen.blit(self.rotated_car_image, self.rect)


    def rotate(self, left=False, right=False):
        if left:
            self.angle = self.angle + 3
        if right:
            self.angle = self.angle - 3


    def accelerate(self):
        self.speed = self.speed + self.acceleration_rate
        if self.speed > self.max_speed:
            self.speed = self.max_speed


    def deaccelerate(self):
        self.speed = self.speed - self.acceleration_rate
        if self.speed < 0:
            self.speed = 0


    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.accelerate()
        if keys[pygame.K_DOWN]:
            self.deaccelerate()
        if keys[pygame.K_LEFT]:
            self.rotate(left = True)
        if keys[pygame.K_RIGHT]:
            self.rotate(right = True)

# Bir vector düşün çapraz şekilde gidiyor. Bu vectorun yataydaki mesafesi Vcos(a) ve dikeydeki mesafesi Vsin(a)
# Arabanın güncel konumununa bu mesafeleri ekliyoruz x = x + Vcos(a) , y = y + Vsin(a)
        self.x += math.cos(math.radians(self.angle)) * self.speed # cos ve sin'i radyan cinsinden yazarız, derece kabul etmiyor
        self.y -= math.sin(math.radians(self.angle)) * self.speed # ekranın sol üst köşesi (0,0) yani y ekseni aşağı doğru artar. Yukarı çıkmak için y yi azaltırız.


    def ai_update(self, track_object, key_pressed):
        self.accelerate()
        if key_pressed == 'LEFT':
            self.rotate(left=True)
        elif key_pressed == 'RIGHT':
            self.rotate(right=True)

        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y -= math.sin(math.radians(self.angle)) * self.speed

        if self.is_off_track(track_object):
            self.speed_penalty()


    def speed_penalty(self):
        self.speed = self.speed * 0.5
        if self.speed < 0.5:
            self.speed = 0.5


    def is_off_track(self, track_object):
        initial_x = int(self.x)
        initial_y = int(self.y)
        if not (0 <= initial_x < 1530 and 0 <= initial_y < 790):
            return True
        pixel_color = track_object.track_image.get_at((initial_x, initial_y))
        off_track_color = track_object.OFF_TRACK_COLOR

        if (pixel_color[0] == off_track_color[0] and
            pixel_color[1] == off_track_color[1] and
            pixel_color[2] == off_track_color[2]):
            return True
        return False


    def get_sensor_data(self, track_object):
        initial_x = self.x
        initial_y = self.y
        initial_angle = self.angle

        direct_forward_angle = initial_angle
        diagonal_left_angle = initial_angle + 45
        diagonal_right_angle = initial_angle - 45

        direct_forward_distance = self.send_ray(track_object, direct_forward_angle)
        diagonal_left_distance = self.send_ray(track_object, diagonal_left_angle)
        diagonal_right_distance = self.send_ray(track_object, diagonal_right_angle)

        self.sensor_distances = [diagonal_left_distance, direct_forward_distance, diagonal_right_distance]

        return [diagonal_left_distance, direct_forward_distance, diagonal_right_distance]


    def send_ray(self, track_object, angle):
        x = self.x
        y = self.y
        angle_rad = math.radians(angle)

        step_x = math.cos(angle_rad)
        step_y = -math.sin(angle_rad)
        distance = 0.0

        while distance < 200:
            x = x + step_x # baştaki koordinatlara her 3 açımızdan biri için: onların x ve y değerlerini eklicez ki aynı directionda adım adım ilerlesin
            y = y + step_y # adım adım ilerleyecek her adımda pikselin yeşil olup olmadığını kontrol edecek(pist dışı mı diye) Eğer yeşil ise distance'ı return et.
            distance += 1.0

            if not (0 <= x < 1530 and 0 <= y < 790): # ekran dışına çıktıysa break döngüden çık zaten.
                break

            pixel_color = track_object.track_image.get_at((int(x), int(y))) # her arttırmada o pikselin rengini alıcaz.
            off_track_color = track_object.OFF_TRACK_COLOR # track classından pist dışının rengini aldık (yeşil) şimdi eşitler mi diyer kontrol edicez.

            if (pixel_color[0] == off_track_color[0] and
                pixel_color[1] == off_track_color[1] and
                pixel_color[2] == off_track_color[2]):
                break # eğer renk yeşilse pist dışına çıktı döngüyü kır break. Şimdi bu noktada elimizde bir distance verisi olacak ve onu döndürücez her bir angle için.
        return distance


