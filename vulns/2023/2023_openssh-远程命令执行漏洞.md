---
title: OpenSSH 远程命令执行漏洞
cve: ''
severity: 中危
type: 远程命令执行
vendor: ''
product: SSH
published: '2023-12-23 23:13:41'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SB7MHqZcY-K8sFu4UebuKzTjIkE3Fov6GeB2XhQX6_aGSibm2U5nb5XfiaWDEvIZdSNe0vu2TD77ER8
references:
- https://blog.qualys.com/vulnerabilities-threat-research/2024/07/01/regresshion-remote-unauthenticated-code-execution-vulnerability-in-openssh-server
- https://support.huaweicloud.com/bulletin-cce/CVE-2024-6387.html
- https://cloud.tencent.com/developer/article/2540331
- https://www.openssh.com/txt/release-9.8
- https://access.redhat.com/security/cve/cve-2024-6387
- https://cert.europa.eu/publications/security-advisories/2024-066/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-openssh-rce-2024
- https://ubuntu.com/blog/ubuntu-regresshion-security-fix
- https://kudelskisecurity.com/research/remote-code-execution-in-opensshs-server-cve-2024-6387---regresshion
- https://github.com/Karmakstylez/CVE-2024-6387
---

# OpenSSH 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SB7MHqZcY-K8sFu4UebuKzTjIkE3Fov6GeB2XhQX6_aGSibm2U5nb5XfiaWDEvIZdSNe0vu2TD77ER8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程命令执行
- **影响产品**：SSH
- **收录日期**：2023-12-23 23:13:41
- **PoC 状态**：Not yet public

## 描述

在 OpenSSH 的 9.6 版本之前，如果用户名或主机名包含 shell 元字符，并且在某些情况下通过扩展标记引用了这些名称，可能会发生操作系统命令注入。例如，一个不受信任的 Git 存储库可能包含一个子模块，其中的用户名或主机名包含 shell 元字符。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.qualys.com/vulnerabilities-threat-research/2024/07/01/regresshion-remote-unauthenticated-code-execution-vulnerability-in-openssh-server
- https://support.huaweicloud.com/bulletin-cce/CVE-2024-6387.html
- https://cloud.tencent.com/developer/article/2540331
- https://www.openssh.com/txt/release-9.8
- https://access.redhat.com/security/cve/cve-2024-6387
- https://cert.europa.eu/publications/security-advisories/2024-066/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-openssh-rce-2024
- https://ubuntu.com/blog/ubuntu-regresshion-security-fix
- https://kudelskisecurity.com/research/remote-code-execution-in-opensshs-server-cve-2024-6387---regresshion
- https://github.com/Karmakstylez/CVE-2024-6387
