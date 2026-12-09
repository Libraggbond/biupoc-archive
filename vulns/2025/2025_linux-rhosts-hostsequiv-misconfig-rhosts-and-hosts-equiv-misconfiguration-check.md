---
title: 'linux-rhosts-hostsequiv-misconfig: Rhosts and Hosts.equiv Misconfiguration Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux Rhosts Hosts Equiv Misconfig
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rhosts-hostsequiv-misconfig.yaml
biupoc_url: https://poc.biu.life/ti/U4TBbwkYyJlCCGcpGyF0p_ib02pYSScNVqCQ4D39Ed5xJ9sfSTG8dHKS81NWGhv2XjIIP0Qv3cmX49l73o4eYP_wMIwQVV9yieYZMPnPGySmOcpZnuU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rhosts-hostsequiv-misconfig.yaml
- https://cve.imfht.com/poc_detail/61598ad37f81f7bb54958c90fd3570720f4a75cf
- https://man7.org/linux/man-pages/man5/hosts.equiv.5.html
- https://www.tenable.com/audits/items/DISA_STIG_RHEL_6_v2r1.audit:f8f3ba3ba2780b939faf3192ea8e341b
- https://docs.oracle.com/cd/E19120-01/open.solaris/819-1634/remotehowtoaccess-36082/index.html
- https://jae1590.tistory.com/168
- https://www.blackhatethicalhacking.com/articles/how-misconfigurations-in-linux-can-leave-you-vulnerable-to-attackers/
---

# linux-rhosts-hostsequiv-misconfig: Rhosts and Hosts.equiv Misconfiguration Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U4TBbwkYyJlCCGcpGyF0p_ib02pYSScNVqCQ4D39Ed5xJ9sfSTG8dHKS81NWGhv2XjIIP0Qv3cmX49l73o4eYP_wMIwQVV9yieYZMPnPGySmOcpZnuU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux Rhosts Hosts Equiv Misconfig
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Assessed the presence and configuration of .rhosts and /etc/hosts.equiv files. Files with unsafe '+' entries, incorrect permissions, or improper ownership could have permitted unauthorized remote command execution via rlogin or rsh.

## PoC

```yaml
id: linux-rhosts-hostsequiv-misconfig

info:
  name: Rhosts and Hosts.equiv Misconfiguration Check
  author: songyaeji
  severity: high
  description: |
    Assessed the presence and configuration of .rhosts and /etc/hosts.equiv files. Files with unsafe '+' entries, incorrect permissions, or improper ownership could have permitted unauthorized remote command execution via rlogin or rsh.
  reference:
    - https://isms.kisa.or.kr
    - https://linux.die.net/man/5/hosts.equiv
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      check_hosts_equiv() {
          if [ -f /etc/hosts.equiv ]; then
              echo "[FOUND] /etc/hosts.equiv exists"
              ls -l /etc/hosts.equiv
              if grep -q '^\+' /etc/hosts.equiv; then
                  echo "[WARN] Unsafe '+' entry found in /etc/hosts.equiv"
              fi
              perms=$(stat -c "%a" /etc/hosts.equiv)
              owner=$(stat -c "%U" /etc/hosts.equiv)
              if [ "$perms" -gt 644 ] || [ "$owner" != "root" ]; then
                  echo "[WARN] /etc/hosts.equiv has improper permissions or ownership"
              fi
          fi
      }

      check_rhosts() {
          find /home /root -maxdepth 2 -name ".rhosts" 2>/dev/null | while read rhost; do
              echo "[FOUND] $rhost"
              ls -l "$rhost"
              if grep -q '^\+' "$rhost"; then
                  echo "[WARN] Unsafe '+' entry found in $rhost"
              fi
              perms=$(stat -c "%a" "$rhost")
              owner=$(stat -c "%U" "$rhost")
              if [ "$perms" -gt 600 ] || [ "$owner" != "root" ]; then
                  echo "[WARN] $rhost has improper permissions or ownership"
              fi
          done
      }

      check_hosts_equiv
      check_rhosts

    matchers:
      - type: word
        part: response
        words:
          - "/etc/hosts.equiv"
          - ".rhosts"
          - "[WARN]"
# digest: 490a00463044022055990939cd2ff6e0a667754a6946d386089f4113dec88883b5db24420baf3ebc022058e5e428009c5edab46a409bddb9a4ea3104561a85f3683e1c5ee940a6315038:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-rhosts-hostsequiv-misconfig-rhosts-and-hosts-equiv-misconfiguration-check.yaml`](../../pocs/2025/2025_linux-rhosts-hostsequiv-misconfig-rhosts-and-hosts-equiv-misconfiguration-check.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rhosts-hostsequiv-misconfig.yaml
- https://cve.imfht.com/poc_detail/61598ad37f81f7bb54958c90fd3570720f4a75cf
- https://man7.org/linux/man-pages/man5/hosts.equiv.5.html
- https://www.tenable.com/audits/items/DISA_STIG_RHEL_6_v2r1.audit:f8f3ba3ba2780b939faf3192ea8e341b
- https://docs.oracle.com/cd/E19120-01/open.solaris/819-1634/remotehowtoaccess-36082/index.html
- https://jae1590.tistory.com/168
- https://www.blackhatethicalhacking.com/articles/how-misconfigurations-in-linux-can-leave-you-vulnerable-to-attackers/
