---
title: Windows SMBv3 客户端/服务器远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Windows
published: '2020-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wl-e60KzmD9yq3h8kF_b8tYnh9oOlMR3lCfiz8ILZgdjjFlyFDxzXn7ww_OP0nV6jJgORoeUz7kfTj_3dX_0bTMqJtJw89MQ7UbM8QVWYd_nlbdJ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-0796
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796
- https://blog.qualys.com/vulnerabilities-threat-research/2020/03/11/microsoft-windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796
- https://www.cnblogs.com/renhaoblog/p/13035409.html
- https://help.aliyun.com/zh/ecs/vulnerability-announcement-or-windows-smbv3-remote-code-execution-vulnerability
- https://cloud.tencent.com/developer/article/1937098
- https://www.freebuf.com/vuls/232129.html
- https://nsfocusglobal.com/windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796-technical-analysis-and-solution-2/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2020-0796/
- https://claroty.com/blog/updated-advisory-new-wormable-vulnerability-in-microsoft-smbv3-cve-2020-0796
---

# Windows SMBv3 客户端/服务器远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wl-e60KzmD9yq3h8kF_b8tYnh9oOlMR3lCfiz8ILZgdjjFlyFDxzXn7ww_OP0nV6jJgORoeUz7kfTj_3dX_0bTMqJtJw89MQ7UbM8QVWYd_nlbdJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Windows
- **收录日期**：2020-03-13
- **PoC 状态**：Not yet public

## 描述

2020年3月11日，长亭应急响应中心监测到微软官方发布安全公告，披露某些Windows版本的SMBv3协议实现压缩功能存在一处远程代码执行漏洞。成功利用该漏洞的攻击者可以在目标SMB服务器或SMB客户端上执行代码。目前微软官方已提供安全补丁，并提供了无需安装补丁的缓解措施。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-0796
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796
- https://blog.qualys.com/vulnerabilities-threat-research/2020/03/11/microsoft-windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796
- https://www.cnblogs.com/renhaoblog/p/13035409.html
- https://help.aliyun.com/zh/ecs/vulnerability-announcement-or-windows-smbv3-remote-code-execution-vulnerability
- https://cloud.tencent.com/developer/article/1937098
- https://www.freebuf.com/vuls/232129.html
- https://nsfocusglobal.com/windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796-technical-analysis-and-solution-2/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2020-0796/
- https://claroty.com/blog/updated-advisory-new-wormable-vulnerability-in-microsoft-smbv3-cve-2020-0796
