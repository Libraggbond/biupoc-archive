---
title: 'home-env-permission: User Home Directory and Shell Environment File Ownership & Permission'
cve: ''
severity: 中危
type: ''
vendor: ''
product: home env permission
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/home-env-permission.yaml
biupoc_url: https://poc.biu.life/ti/89mqk1WRzOPmKEpsYfuPfTAhDbW3G-gsZoc2oJw0HYlX6kJ9oCvE_soVVH90_EcKsehc61xxtXAL3wO8sQ48Ru_k-GWr70NSUaQSzAxCIoPY0paHPzaWdOa0lnZXazODW54PU1MMvA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://oneuptime.com/blog/post/2026-03-02-how-to-manage-user-home-directory-permissions-on-ubuntu/view
- https://unix.stackexchange.com/questions/315799/default-permissions-on-linux-home-directories
- https://serverfault.com/questions/92420/what-should-be-the-ideal-home-directory-permissions-in-linux
- https://www.redhat.com/en/blog/linux-file-permissions-explained
- https://unix.stackexchange.com/questions/76532/what-type-of-permissions-should-a-users-home-directory-and-files-have
- https://hbctraining.github.io/Intro-to-shell-fasrc-flipped/lessons/07_permissions_and_environment_variables.html
- https://askubuntu.com/questions/1182275/give-user-access-to-directory-in-another-users-home-folder
- https://superuser.com/questions/303910/ubuntu-default-access-mode-permissions-for-users-home-dir-home-user
- https://serverfault.com/questions/1055958/no-login-no-home-dir-user-gets-permission-for-denied-redhat8
---

# home-env-permission: User Home Directory and Shell Environment File Ownership & Permission

> 数据来源：[BiuPoC](https://poc.biu.life/ti/89mqk1WRzOPmKEpsYfuPfTAhDbW3G-gsZoc2oJw0HYlX6kJ9oCvE_soVVH90_EcKsehc61xxtXAL3wO8sQ48Ru_k-GWr70NSUaQSzAxCIoPY0paHPzaWdOa0lnZXazODW54PU1MMvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：home env permission
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Shell startup and environment files (e.g., .bashrc, .bash_profile, .bash_logout) were not owned by the user or root and had insecure write permissions.Malicious users could manipulate environment variables or inject commands.

## PoC

```yaml
id: home-env-permission

info:
  name: User Home Directory and Shell Environment File Ownership & Permission
  author: songyaeji
  severity: medium
  description: |
    Shell startup and environment files (e.g., .bashrc, .bash_profile, .bash_logout) were not owned by the user or root and had insecure write permissions.Malicious users could manipulate environment variables or inject commands.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,compliance,kisa

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      for user in $(awk -F: '$6 ~ /^\/home/ {print $1}' /etc/passwd); do
        HOME_DIR=$(eval echo ~$user)
        find "$HOME_DIR" -maxdepth 1 -type f \
          \( -name ".bashrc" -o -name ".bash_profile" -o -name ".bash_logout" \) \
          -exec ls -l {} \; | awk -v usr="$user" '{print $0, "EXPECTED_USER="usr}'
      done

    matchers:
      - type: regex
        name: insecure-perms
        part: response
        regex:
          - "^-.{5}w"   # group writable
          - "^-.{8}w"   # other/world writable

      - type: regex
        name: invalid-owner
        part: response
        regex:
          - "^\\S+\\s+\\S+\\s+(?!root|.*EXPECTED_USER=)"
# digest: 490a0046304402200d1c1eb3e56074bf3daf7445e93706d95501decf32ee59f9d155f9d07f56d988022070e34135003e30cdd8a2aea1d25fef4df3cb8b9e354d0511a38a1dace28b16b0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_home-env-permission-user-home-directory-and-shell-environment-file-ownership-permission.yaml`](../../pocs/2025/2025_home-env-permission-user-home-directory-and-shell-environment-file-ownership-permission.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/home-env-permission.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://oneuptime.com/blog/post/2026-03-02-how-to-manage-user-home-directory-permissions-on-ubuntu/view
- https://unix.stackexchange.com/questions/315799/default-permissions-on-linux-home-directories
- https://serverfault.com/questions/92420/what-should-be-the-ideal-home-directory-permissions-in-linux
- https://www.redhat.com/en/blog/linux-file-permissions-explained
- https://unix.stackexchange.com/questions/76532/what-type-of-permissions-should-a-users-home-directory-and-files-have
- https://hbctraining.github.io/Intro-to-shell-fasrc-flipped/lessons/07_permissions_and_environment_variables.html
- https://askubuntu.com/questions/1182275/give-user-access-to-directory-in-another-users-home-folder
- https://superuser.com/questions/303910/ubuntu-default-access-mode-permissions-for-users-home-dir-home-user
- https://serverfault.com/questions/1055958/no-login-no-home-dir-user-gets-permission-for-denied-redhat8
