from torch.utils.data import Dataset
from PIL import Image
import os


class MyData(Dataset):
    # Custom Dataset class for loading images from disk
    # Each folder name is treated as the label

    def __init__(self, root_dir, label_dir):
        # Store dataset paths
        self.root_dir = root_dir
        self.label_dir = label_dir

        # Full path to the folder of one class
        self.path = os.path.join(root_dir, label_dir)

        # List all image file names in this folder
        self.img_path = os.listdir(self.path)

    def __getitem__(self, idx):
        # Get image name by index
        img_name = self.img_path[idx]

        # Build full path to the image file
        img_item_path = os.path.join(self.root_dir, self.label_dir, img_name)

        # Load image using PIL
        img = Image.open(img_item_path)

        # Use folder name as label
        label = self.label_dir

        return img, label

    def __len__(self):
        # Total number of images in this dataset
        return len(self.img_path)


# Example usage
root_dir = "dataset/train"
ants_label_dir = "ants_image"
bees_label_dir = "bees_image"

# Create datasets for each class
ants_dataset = MyData(root_dir, ants_label_dir)
bees_dataset = MyData(root_dir, bees_label_dir)

# Load and display one sample image
img, label = bees_dataset[0]
img.show()
