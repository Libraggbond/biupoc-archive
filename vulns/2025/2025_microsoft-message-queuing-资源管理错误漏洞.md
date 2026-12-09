---
title: Microsoft Message Queuing 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: microsoft
product: Microsoft Message Queuing
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/52yHeA2G7bCA6aJdautRR7ZkPjkwjDltJcM0hbMo39NDH4v6vNLDBgpq-O8r8EVgHaqBX3_sVR5oOrmM4fQfUVl2OEyWJx40NEurk5w
references:
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30080
- https://www.hvust.edu.cn/news/newsDetail/18388
- https://cloud.tencent.com/developer/article/2611318
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-30080-microsoft-message-queuing-msmq-remote-code-execution-vulnerability
- https://starmap.dbappsecurity.com.cn/info/13591
- https://www.ithome.com.tw/news/172890
- https://www.secrss.com/articles/59588
---

# Microsoft Message Queuing 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/52yHeA2G7bCA6aJdautRR7ZkPjkwjDltJcM0hbMo39NDH4v6vNLDBgpq-O8r8EVgHaqBX3_sVR5oOrmM4fQfUVl2OEyWJx40NEurk5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Microsoft Message Queuing
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Message Queuing是用于实现需要高性能的异步和同步场景的解决方案。 Microsoft Message Queuing存在资源管理错误漏洞。攻击者利用该漏洞导致系统拒绝服务。以下产品和版本受到影响：Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2008 for 32-bit Systems Service Pack 2,Windows Server 2008 for 32-bit Systems Service Pack 2 (Server Core installation),Windows Server 2008 for x64-based Systems Service Pack 2,Windows Server 2008 for x64-based Systems Service Pack 2 (Server Core installation),Windows Server 2008 R2 for x64-based Systems Service Pack 1,Windows Server 2008 R2 for x64-based Systems Service Pack 1 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation),Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30080
- https://www.hvust.edu.cn/news/newsDetail/18388
- https://cloud.tencent.com/developer/article/2611318
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-30080-microsoft-message-queuing-msmq-remote-code-execution-vulnerability
- https://starmap.dbappsecurity.com.cn/info/13591
- https://www.ithome.com.tw/news/172890
- https://www.secrss.com/articles/59588
