# -*- coding: utf-8 -*-
"""
${FILE_NAME} module containing :class:`~nodedge.${FILE_NAME}.<ClassName>` class.
"""
import os

import numpy as np
import pyqtgraph as pg
import pyqtgraph.exporters

from nodedge.utils import butterLowpassFilter


def test_butter_lowpass_filter():
    # A slow signal with a known, out-of-band component. Random endpoints can
    # overshoot the input range because filtfilt extrapolates at the boundaries.
    t = np.arange(200)
    signal = np.sin(2 * np.pi * 0.01 * t)
    inArr = signal + 0.5 * np.sin(2 * np.pi * 0.4 * t)

    outArr = butterLowpassFilter(inArr, 0.1, 1, 1)

    plt = pg.plot(inArr, pen=pg.mkPen("b", width=1), name="original")
    plt.plot(outArr, pen=pg.mkPen("r", width=1), name="filtered")
    exporter = pg.exporters.ImageExporter(plt.plotItem)
    exporter.parameters()["width"] = 1500
    outputPath = "tests_outputs/utils_tests"
    outputFilename = outputPath + "/test_butter_lowpass_filter.png"
    if os.path.exists(outputFilename):
        os.remove(outputFilename)
    else:
        os.makedirs(outputPath, exist_ok=True)
    exporter.export(outputFilename)

    assert np.greater_equal(outArr, np.min(inArr)).all()
    assert np.less_equal(outArr, np.max(inArr)).all()
    assert np.std(outArr) < np.std(inArr)
    np.testing.assert_allclose(outArr[10:-10], signal[10:-10], atol=0.02)
