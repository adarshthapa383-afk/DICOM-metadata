
import datetime
import numpy as np
from PIL import Image
import pydicom
from pydicom.dataset import FileDataset, FileMetaDataset
from pydicom.uid import (
    ExplicitVRLittleEndian,
    SecondaryCaptureImageStorage,
    generate_uid,
)

# Load the JPG image
img = Image.open("input.jpg").convert("RGB")
pixel_array = np.asarray(img, dtype=np.uint8)

# Generate unique UIDs
sop_uid = generate_uid()
study_uid = generate_uid()
series_uid = generate_uid()

# DICOM file metadata
file_meta = FileMetaDataset()
file_meta.MediaStorageSOPClassUID = SecondaryCaptureImageStorage
file_meta.MediaStorageSOPInstanceUID = sop_uid
file_meta.TransferSyntaxUID = ExplicitVRLittleEndian
file_meta.ImplementationClassUID = generate_uid()

# Create DICOM dataset
ds = FileDataset(
    "output.dcm",
    {},
    file_meta=file_meta,
    preamble=b"\0" * 128
)

# Patient information (use authorized values)
ds.PatientName = "TEST^PATIENT"
ds.PatientID = "TEST001"
ds.PatientSex = "O"

# Study information
ds.StudyInstanceUID = study_uid
ds.SeriesInstanceUID = series_uid
ds.SOPInstanceUID = sop_uid
ds.SOPClassUID = SecondaryCaptureImageStorage
ds.Modality = "OT"

ds.StudyDescription = "JPEG Conversion"
ds.SeriesDescription = "Secondary Capture"
ds.SeriesNumber = 1
ds.InstanceNumber = 1

# Date and time
dt = datetime.datetime.now()
ds.StudyDate = dt.strftime("%Y%m%d")
ds.StudyTime = dt.strftime("%H%M%S")

# Image pixel attributes
ds.Rows = pixel_array.shape[0]
ds.Columns = pixel_array.shape[1]
ds.SamplesPerPixel = 3
ds.PhotometricInterpretation = "RGB"
ds.PlanarConfiguration = 0
ds.BitsAllocated = 8
ds.BitsStored = 8
ds.HighBit = 7
ds.PixelRepresentation = 0

# Add pixel data
ds.PixelData = pixel_array.tobytes()

# Save the DICOM file
ds.save_as("output.dcm", enforce_file_format=True)

print("Successfully converted input.jpg to output.dcm!")

