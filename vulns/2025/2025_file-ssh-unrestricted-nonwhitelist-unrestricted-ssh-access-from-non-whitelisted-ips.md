---
title: 'file-ssh-unrestricted-nonwhitelist: Unrestricted SSH Access from Non-Whitelisted IPs'
cve: ''
severity: ''
type: ''
vendor: ''
product: file-ssh-unrestricted-nonwhitelist
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-ssh-ip-whitelist.yaml
biupoc_url: https://poc.biu.life/ti/gppWV1zS71s1PRuLl3bp_OAIUXzQJ9ozUaYsSleuP8sCw1FBigY7oxidyKib1QNNqFKgTcLMZEVOPsq5U3iBd6EKR8IF64wlJRFYAbtw0-vMRPBP-ZPIWnmLfAg
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://cloudcone.com/docs/article/how-to-restrict-ssh-access-only-to-specific-ips/
- https://serverfault.com/questions/207381/how-to-restrict-ssh-login-to-a-specific-ip-or-host
- https://docs.rackspace.com/docs/restrict-ssh-login-to-a-specific-ip-or-host
- https://unix.stackexchange.com/questions/406245/limit-ssh-access-to-specific-clients-by-ip-address
---

# file-ssh-unrestricted-nonwhitelist: Unrestricted SSH Access from Non-Whitelisted IPs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gppWV1zS71s1PRuLl3bp_OAIUXzQJ9ozUaYsSleuP8sCw1FBigY7oxidyKib1QNNqFKgTcLMZEVOPsq5U3iBd6EKR8IF64wlJRFYAbtw0-vMRPBP-ZPIWnmLfAg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file-ssh-unrestricted-nonwhitelist
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH access is not restricted to specific IP addresses, allowing connections from any source. This increases the risk of unauthorized access and brute-force attacks.

## PoC

```yaml
id: file-ssh-unrestricted-nonwhitelist

info:
  name: Unrestricted SSH Access from Non-Whitelisted IPs
  author: pussycat0x
  severity: unknown
  description: |
    SSH access is not restricted to specific IP addresses, allowing connections from any source. This increases the risk of unauthorized access and brute-force attacks.
  remediation: |
    Restrict SSH to specific IPs in /etc/ssh/sshd_config by setting ListenAddress <trusted-IP> and restarting the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.cyberciti.biz/tips/howto-openssh-sshd-listen-multiple-ip-address.html
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers:
      - type: word
        words:
          - "#ListenAddress"
# digest: 4a0a00473045022065771ef7cf458bc76abc58c0e2640f8a63ac7dd04f2f10eaffa252e1974fba0f022100f4be80a705aa942650d077d3da0c9639e5b2180181a96bbae70f343b86d79b34:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-ssh-unrestricted-nonwhitelist-unrestricted-ssh-access-from-non-whitelisted-ips.yaml`](../../pocs/2025/2025_file-ssh-unrestricted-nonwhitelist-unrestricted-ssh-access-from-non-whitelisted-ips.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-ssh-ip-whitelist.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://cloudcone.com/docs/article/how-to-restrict-ssh-access-only-to-specific-ips/
- https://serverfault.com/questions/207381/how-to-restrict-ssh-login-to-a-specific-ip-or-host
- https://docs.rackspace.com/docs/restrict-ssh-login-to-a-specific-ip-or-host
- https://unix.stackexchange.com/questions/406245/limit-ssh-access-to-specific-clients-by-ip-address
