---
title: Microsoft Message Queuing远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: microsoft
product: Microsoft Message Queuing
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oDD27n-39K3Gjo9bPUjxuAWcOnfj_amiLjGKYokBSofkPCRZpzYkK6xifva7ijShXHZidayBW5yGhz0VN93QCW62IYz9CGJD1SA_dw
references:
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21554
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30080
- https://nvd.nist.gov/vuln/detail/cve-2023-21554
- https://nvd.nist.gov/vuln/detail/cve-2024-30080
- https://www.tenable.com/plugins/nessus/175373
- https://www.tenablecloud.cn/plugins/nessus/175373
- https://www.zoemurmure.top/posts/cve_2023_21554/
- https://www.ibm.com/think/x-force/msmq-queuejumper-rce-vulnerability-technical-analysis
- https://www.automox.com/worklets/mitigate-msmq-rce-windows
- https://www.threatdown.com/blog/patch-now-critical-rce-vulnerability-in-microsoft-message-queuing/
- https://www.sxxdckj.com/cms/a/Microsoft-Message-Queuing-yuan-cheng-dai-ma-zhi-xing-lou-dong-CNVD-2024-04953.html
- https://www.cnvd.org.cn/patchInfo/show/475731
- https://github.com/leongxudong/MSMQ-Vulnerability
---

# Microsoft Message Queuing远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oDD27n-39K3Gjo9bPUjxuAWcOnfj_amiLjGKYokBSofkPCRZpzYkK6xifva7ijShXHZidayBW5yGhz0VN93QCW62IYz9CGJD1SA_dw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Microsoft Message Queuing
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Microsoft Message Queuing存在远程代码执行漏洞，此漏洞是由于溢出导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21554
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30080
- https://nvd.nist.gov/vuln/detail/cve-2023-21554
- https://nvd.nist.gov/vuln/detail/cve-2024-30080
- https://www.tenable.com/plugins/nessus/175373
- https://www.tenablecloud.cn/plugins/nessus/175373
- https://www.zoemurmure.top/posts/cve_2023_21554/
- https://www.ibm.com/think/x-force/msmq-queuejumper-rce-vulnerability-technical-analysis
- https://www.automox.com/worklets/mitigate-msmq-rce-windows
- https://www.threatdown.com/blog/patch-now-critical-rce-vulnerability-in-microsoft-message-queuing/
- https://www.sxxdckj.com/cms/a/Microsoft-Message-Queuing-yuan-cheng-dai-ma-zhi-xing-lou-dong-CNVD-2024-04953.html
- https://www.cnvd.org.cn/patchInfo/show/475731
- https://github.com/leongxudong/MSMQ-Vulnerability
