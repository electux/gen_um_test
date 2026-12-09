# -*- coding: UTF-8 -*-

'''
Module
    opt_validator_test.py
Copyright
    Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    gen_um_test is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    gen_um_test is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Unit tests for GenUmTestBundleOptionsValidator class.
'''

from __future__ import annotations

from unittest import TestCase

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError

from gen_um_test.setup.opt_validator import GenUmTestBundleOptionsValidator
from gen_um_test.setup.options import GenUmTestBundleOptions

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2027, https://vroncevic.github.io/gen_um_test'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/gen_um_test/blob/dev/LICENSE'
__version__ = '1.0.3'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class TestGenUmTestBundleOptionsValidator(TestCase):
    '''
        Unit tests for GenUmTestBundleOptionsValidator.
    '''

    def test_validate_success(self) -> None:
        '''
            Tests successful options validation.
        '''
        options: GenUmTestBundleOptions = {'info_file': 'gen_um_test/infrastructure/config/gen_um_test.cfg'}
        GenUmTestBundleOptionsValidator.validate(options)
        self.assertTrue(GenUmTestBundleOptionsValidator.is_valid(options))

    def test_validate_none_or_invalid(self) -> None:
        '''
            Tests failure on None, invalid type, or invalid field type.
        '''
        with self.assertRaises(ATSValueError):
            GenUmTestBundleOptionsValidator.validate(None)  # type: ignore[arg-type]
        self.assertFalse(GenUmTestBundleOptionsValidator.is_valid(None))  # type: ignore[arg-type]

        with self.assertRaises(ATSTypeError):
            GenUmTestBundleOptionsValidator.validate('not_a_mapping')  # type: ignore[arg-type]
        self.assertFalse(GenUmTestBundleOptionsValidator.is_valid('not_a_mapping'))  # type: ignore[arg-type]

        with self.assertRaises(ATSTypeError):
            GenUmTestBundleOptionsValidator.validate({'info_file': 123})  # type: ignore[arg-type]
        self.assertFalse(GenUmTestBundleOptionsValidator.is_valid({'info_file': 123}))  # type: ignore[arg-type]
