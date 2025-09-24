import cv2
import numpy as np

def apply_filter(image, filter_type):
    """Applies a filter to the given image."""
    filtered_image = image.copy()

    if filter_type == "original":
        return filtered_image

    elif filter_type == "red_tint":
        filtered_image[:, :, 1] = 0 
        filtered_image[:, :, 0] = 0  

    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0 
        filtered_image[:, :, 2] = 0  

    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0  
        filtered_image[:, :, 2] = 0 

    elif filter_type == "sobel":
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
        sobel = cv2.magnitude(sobel_x, sobel_y)
        sobel = np.uint8(np.clip(sobel, 0, 255))
        filtered_image = cv2.cvtColor(sobel, cv2.COLOR_GRAY2BGR)

    elif filter_type == "canny":
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray_image, 100, 200)
        filtered_image = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    elif filter_type == "Laplacian Edge Detection":
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
        laplacian_img = laplacian.astype(np.uint8)
        filtered_image = cv2.cvtColor( laplacian_img, cv2.COLOR_GRAY2BGR)
    elif filter_type == "Gaussian Blur Edge Detection":
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        print("Adjust kernel size for Gaussian Blur Edge Detection")
        kernel_size = int(input("Enter kernel size (odd number): "))
        blurred_image = cv2.GaussianBlur(gray_image, (kernel_size, kernel_size), 0)
        filtered_image = cv2.cvtColor( blurred_image, cv2.COLOR_GRAY2BGR)

    elif filter_type == "Median Filtering":
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        print("Adjust kernel size for Median Filtering")
        kernel_size = int(input("Enter kernel size (odd number): "))
        median_image = cv2.medianBlur(gray_image, kernel_size)
        filtered_image = cv2.cvtColor( median_image, cv2.COLOR_GRAY2BGR)

    return filtered_image


image_path = 'bird.jpg'
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Image '{image_path}' not found.")
else:
    filter_type = "original"
    print("Press the following keys to apply filters:")
    print("r: red_tint")
    print("g: green_tint")
    print("b: blue_tint")
    print("s: sobel")
    print("c: canny")
    print("l: Laplacian Edge Detection")
    print("d: Gaussian Blur Edge Detection")
    print("m: Median Filtering")
    print("o: original")
    print("q: quit")

    while True:
        filtered_image = apply_filter(image, filter_type)
        cv2.imshow("Filtered Image", filtered_image)
        key = cv2.waitKey(0) & 0xFF

        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('g'):
            filter_type = "green_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord('s'):
            filter_type = "sobel"
        elif key == ord('c'):
            filter_type = "canny"
        elif key == ord('l'):
            filter_type = "Laplacian Edge Detection"
        elif key == ord('d'):
            filter_type = "Gaussian Blur Edge Detection"
        elif key == ord('m'):
            filter_type = "Median Filtering"
        elif key == ord('o'):
            filter_type = "original"
        elif key == ord('q'):
            print("Exiting...")
            break
        else:
            print("Invalid key. Use r, g, b, s, c, l, d, m, o, or q.")

    cv2.destroyAllWindows()