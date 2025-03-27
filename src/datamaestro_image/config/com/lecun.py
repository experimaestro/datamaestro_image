from datamaestro.definitions import dataset
from datamaestro_image.data import ImageClassification, LabelledImages, IDXImage
from datamaestro.download.single import file_from_url


@dataset()
def mnist() -> ImageClassification[LabelledImages, None, LabelledImages]:
    # Train images
    train_images = file_from_url(
        "train_images.idx",
        "https://ossci-datasets.s3.amazonaws.com/mnist/train-images-idx3-ubyte.gz",
    )
    train_labels = file_from_url(
        "train_labels.idx",
        "https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz",
    )

    # Test images
    test_images = file_from_url(
        "test_images.idx",
        "https://ossci-datasets.s3.amazonaws.com/mnist/t10k-images-idx3-ubyte.gz",
    )
    test_labels = file_from_url(
        "test_labels.idx",
        "https://ossci-datasets.s3.amazonaws.com/mnist/t10k-labels-idx1-ubyte.gz",
    )

    return ImageClassification(
        train=LabelledImages(
            images=IDXImage(path=train_images), labels=IDXImage(path=train_labels)
        ),
        test=LabelledImages(
            images=IDXImage(path=test_images), labels=IDXImage(path=test_labels)
        ),
    )
