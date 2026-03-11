import numpy as np


def acceleration_magnitude(accx, accy, accz):

    return np.sqrt(accx**2 + accy**2 + accz**2)


def gyro_magnitude(gyrox, gyroy, gyroz):

    return np.sqrt(gyrox**2 + gyroy**2 + gyroz**2)


def compute_variance(values):

    return np.var(values)


def compute_std(values):

    return np.std(values)