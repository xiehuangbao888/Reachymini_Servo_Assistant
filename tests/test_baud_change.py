"""Baud writes must be scoped, verified, and invalidate the old connection."""
from test_web_tool import ToolTests

class BaudTests(ToolTests):
    def test_baud_success(self):
        self.tool.do_backup({})
        result = self.tool.do_change_baud(dict(servo_id=15, baudrate=57600, confirm='BAUD 15 1000000 TO 57600'))
        self.assertIn('成功', result)
        self.assertEqual(self.bus.writes, [(15,64,1,0),(15,8,1,1)])
        self.assertIsNone(self.tool.connection)
        self.assertFalse(self.tool.backup['valid'])

    def test_baud_bad_confirmation_no_write(self):
        self.tool.do_backup({})
        with self.assertRaises(ValueError):
            self.tool.do_change_baud(dict(servo_id=15, baudrate=57600, confirm='wrong'))
        self.assertEqual(self.bus.writes, [])

    def test_baud_write_failure_disconnects(self):
        self.tool.do_backup({})
        self.bus.fail_write = (15,8)
        with self.assertRaises(RuntimeError):
            self.tool.do_change_baud(dict(servo_id=15, baudrate=57600, confirm='BAUD 15 1000000 TO 57600'))
        self.assertIsNone(self.tool.connection)
