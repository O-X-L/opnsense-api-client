#!/usr/bin/python
# -*- coding: utf-8 -*-

# GNU General Public License v3.0+ (see https://www.gnu.org/licenses/gpl-3.0.txt)

# see: https://docs.opnsense.org/development/api/core/interfaces.html

from basic.ansible import AnsibleModule

from plugins.module_utils.base.handler import \
    module_dependency_error, MODULE_EXCEPTIONS

try:
    from plugins.module_utils.base.wrapper import module_wrapper
    from plugins.module_utils.defaults.main import \
        OPN_MOD_ARGS, STATE_MOD_ARG, RELOAD_MOD_ARG
    from plugins.module_utils.main.interface_assignment import Assignment

except MODULE_EXCEPTIONS:
    module_dependency_error()


# DOCUMENTATION = 'https://ansible-opnsense.oxl.app/modules/interface.html'
# EXAMPLES = 'https://ansible-opnsense.oxl.app/modules/interface.html'

def run_module(module_input):
    # todo: implement the other ~20 fields
    module_args = dict(
        identifier=dict(
            type='str', required=False, aliases=['id'],
            description='Technical identifier of the interface'
        ),
        lock=dict(
            type='bool', required=False, default=True,
            description='Prevent interface removal.'
        ),
        description=dict(
            type='str', required=False, aliases=['desc']
        ),
        device=dict(
            type='str', required=False, aliases=['if', 'dev'],
            description='Device name to connect this interface to.'
        ),
        **RELOAD_MOD_ARG,
        **STATE_MOD_ARG,
        **OPN_MOD_ARGS,
    )

    result = dict(
        changed=False,
        diff={
            'before': {},
            'after': {},
        }
    )

    module = AnsibleModule(
        module_input=module_input,
        argument_spec=module_args,
        supports_check_mode=True,
    )

    module_wrapper(Assignment(module=module, result=result))
    return result






if __name__ == '__main__':
    pass
