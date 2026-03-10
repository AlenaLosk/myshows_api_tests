INSERT INTO public.series (name, photo, rating, status, review) VALUES
('Ну, погоди!', 'https://avatars.mds.yandex.net/get-ott/13074011/2a0000019a7d291b088d055f80bdb9d2beee/600x900', 9, 'watching', 'Шедевр!')
RETURNING id,name,photo,rating,status,review;