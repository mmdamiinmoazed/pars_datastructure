import cv2

body_cascade = cv2.CascadeClassifier("haarcascade_fullbody.xml")

image_path = "images (3).jpg"

image = cv2.imread(image_path)

if image is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

bodies = body_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5
)

for (x, y, w, h) in bodies:

    cv2.rectangle(
        image,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

cv2.imshow("Body Detection", image)

cv2.imwrite("result.jpg", image)

cv2.waitKey(0)
cv2.destroyAllWindows()