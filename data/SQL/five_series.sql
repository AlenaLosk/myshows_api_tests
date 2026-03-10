INSERT INTO public.series
(name, photo, rating, status, review)
VALUES
('Интерстеллар', 'https://avatars.mds.yandex.net/get-ott/374297/2a00000199b9e70ed453805e53e5943f836f/600x900', 10, 'watching', 'Грандиозно'),
('Что-нибудь', 'https://avatars.mds.yandex.net/get-ott/1652588/2a0000019a35beb2ea055c1f618f512bb27d/600x900', 7, 'will_watch', NULL),
('ЛалаЛенд', 'https://avatars.mds.yandex.net/get-ott/1652588/2a0000019a35beb2ea055c1f618f512bb27d/600x900', 8, 'watched', 'Класс'),
('Чёрное зеркало', 'https://avatars.mds.yandex.net/get-ott/1652588/2a0000019a35beb2ea055c1f618f512bb27d/600x900', 9, 'watching', 'Класс'),
('Чебурашка', NULL, 10, 'watched', NULL)
RETURNING id,name,photo,rating,status,review;