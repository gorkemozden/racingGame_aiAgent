from operator import truediv
import pygame
from car import Car
from track import Track
import pandas as pd
import joblib

pygame.init()
screen = pygame.display.set_mode((1530,790))
pygame.display.set_caption("F1 Racing Game with ML Agent")
clock = pygame.time.Clock()

myCar = Car(1000,740)
aiCar = Car(1000,705 )
myTrack = Track()
ai_model = joblib.load('ai_model.pkl')
print("AI model yüklendi.")


is_recording = False
driving_data = []

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:  # 'R' tuşuna basılırsa
                is_recording = not is_recording  # Değeri tersine çevir (Aç/Kapat)
                if is_recording:
                    print("KAYIT BAŞLADI")
                else:
                    print("KAYIT DURDU")

    myCar.update()

    make_ai_see = aiCar.get_sensor_data(myTrack)
    decision_list = ai_model.predict([make_ai_see])
    ai_decision = decision_list[0]
    aiCar.ai_update(myTrack, ai_decision)

    is_player_off_track = myCar.is_off_track(myTrack)
    is_ai_off_track = aiCar.is_off_track(myTrack)

    if is_recording:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN]:
            pass
        elif is_player_off_track:
            pass
        else:
            sensor_data = myCar.get_sensor_data(myTrack)
            steering_decision = 'STRAIGHT'
            if keys[pygame.K_LEFT]:
                steering_decision = 'LEFT'
            elif keys[pygame.K_RIGHT]:
                steering_decision = 'RIGHT'

            data_row = sensor_data + [steering_decision]
            driving_data.append(data_row)
            print(f"{data_row}")



    # screen.fill((0, 0, 0))
    myTrack.draw(screen)
    myCar.draw(screen)
    aiCar.draw(screen)

    if myCar.is_off_track(myTrack):
        myCar.speed_penalty()
    if aiCar.is_off_track(myTrack):
        aiCar.speed_penalty()

    if myCar.rect.colliderect(myTrack.finish_line_rect):
        running = False  # Oyunu durdur
        print("You won")

    elif aiCar.rect.colliderect(myTrack.finish_line_rect):
        running = False  # Oyunu durdur
        print("AI won")

    pygame.display.flip() # Tüm çizimleri ekranda göster (en aşağıda olmalı çünkü sırasıyla çalıştırıyor)



pygame.time.wait(1000) # 1sn bekle.

if  len(driving_data) > 0:
    column_names = ['Left_Distance', 'Mid_Distance', 'Right_Distance', 'Key Pressed']
    data = pd.DataFrame(driving_data, columns=column_names)
    data.to_csv('data.csv', index=False)
    print("Veri data.csv dosyasına kaydedildi ")
else:
    print("\nOyun kapatıldı.")

pygame.quit() # Döngü bitince oyunu kapat


