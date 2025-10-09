
############################################################
#------------------- get_code_git_rev ---------------------#
############################################################
#   This function controls the Code version used to execute
#   the tests.
#   This function requires a .git folder in the working dir
############################################################

git_cmds = [
            'git rev-parse HEAD',
            'git rev-parse --short HEAD',
            'git tag --points-at HEAD',
            #'git log --decorate HEAD^-1',
]


def get_code_git_rev(file_log='', log_en=False, **kwargs) -> list:
    """Collects git commit information from the local instance of the repository.
        The collected data is logged into 'file_log' if 'log_en' is set.
        The function returns a list of strings recovered by the repository for additional data handling/evaluation.

        :param file_log: a filename including path where the output from the function(s) will eventually be stored
        :param log_en: a boolean communicating if the function should dump its outpu on the file specified by 'file_log'
        :param kwargs: if available they get matched against the data_type keys and if there is a match the value in data_type is updated accordingly

        :key debug: Boolean, enables/disables the shell debug printout from the function (inherited by child func)

        :returns: list of str

        :raises: IOError if can not open log file
    """
    import subprocess
    try:
        debug_b = bool(kwargs.pop('debug', False))
        file_log_exists = bool(file_log != '')

        long_hash = "LONG HASH:\t" + \
                    subprocess.check_output(['git', 'rev-parse', 'HEAD']).decode('ascii')
        short_hash = "SHORT HASH:\t" + \
                     subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD']).decode('ascii')
        tag_entry = subprocess.check_output(['git', 'tag', '--points-at', 'HEAD']).decode('ascii')
        #full_desc = subprocess.check_output(['git', 'log', '--decorate', 'HEAD^-1']).decode('ascii')


        if tag_entry == '':
            tag_entry = "WARNING : No Tag associated to current code commit (working with development code)\r\n"

        str_out = "----------------------------- CODE INFORMATION --------------------------------\r\n" + \
                  tag_entry + short_hash + long_hash + "\r\n"  + \
                  "-------------------------------------------------------------------------------\r\n"

        if debug_b:
            print(str_out)
        if log_en and file_log_exists:
            try:
                f = open(file_log, "a")
            except IOError:
                print("Could not open {}".format(file_log))
                raise IOError
            except:
                pass  # we should handle this
            else:
                for cmd in git_cmds:
                    f.write(f"On BASH, executed -> {cmd} -> successful")
                f.write(str_out)

    except UnicodeDecodeError: # UnicodeDecodeError: 'ascii' codec can't decode byte 0xc3 in position 304: ordinal not in range(128)
        print(" .. ")

    return [tag_entry, long_hash, short_hash] #, full_desc]


