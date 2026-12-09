---
title: Microsoft ICMP远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: microsoft
product: Microsoft
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B_sQ28jEvE9g6s5E3HtMTEm8b1VEhZYtvROuLxqjahr5XYVJU_yDaZqE_R2lD4DGrYlWkqunFaEoGYE5c06hl6g
references:
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-23415
- https://nvd.nist.gov/vuln/detail/CVE-2023-23415
- https://avd.aliyun.com/detail?id=AVD-2023-23415
- https://xxb.ecust.edu.cn/2023/0321/c10001726a10017493/page.htm
- https://ic.cust.edu.cn/wlaq/aqgg/9bdf38af5bb84d0caecde35f4cef3b0f.htm
- https://www.quorumcyber.com/threat-intelligence/remote-code-execution-vulnerability-found-in-microsofts-icmp-handling/
- https://doublepulsar.com/a-look-at-cve-2023-23415-a-windows-icmp-vulnerability-mitigations-which-is-not-a-cyber-meltdown-78a9f7e3e538
- https://soc.cyber.wa.gov.au/advisories/20230315002-Microsoft-Internet-Control-Message-Protocol-%28ICMP%29-Remote-Code-Execution-%28RCE%29-Vulnerability/
- https://www.sentinelone.com/vulnerability-database/cve-2023-23415/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2023-23415/
---

# Microsoft ICMP远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B_sQ28jEvE9g6s5E3HtMTEm8b1VEhZYtvROuLxqjahr5XYVJU_yDaZqE_R2lD4DGrYlWkqunFaEoGYE5c06hl6g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Microsoft
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Internet Control Message Protocol (ICMP) 协议是TCP/IP协议簇的一个子协议，用于在IP主机、路由器之间传递控制消息。raw socket 是一种网络套接字，不需要任何传输层协议格式即可发送/接收IP协议数据包。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-23415
- https://nvd.nist.gov/vuln/detail/CVE-2023-23415
- https://avd.aliyun.com/detail?id=AVD-2023-23415
- https://xxb.ecust.edu.cn/2023/0321/c10001726a10017493/page.htm
- https://ic.cust.edu.cn/wlaq/aqgg/9bdf38af5bb84d0caecde35f4cef3b0f.htm
- https://www.quorumcyber.com/threat-intelligence/remote-code-execution-vulnerability-found-in-microsofts-icmp-handling/
- https://doublepulsar.com/a-look-at-cve-2023-23415-a-windows-icmp-vulnerability-mitigations-which-is-not-a-cyber-meltdown-78a9f7e3e538
- https://soc.cyber.wa.gov.au/advisories/20230315002-Microsoft-Internet-Control-Message-Protocol-%28ICMP%29-Remote-Code-Execution-%28RCE%29-Vulnerability/
- https://www.sentinelone.com/vulnerability-database/cve-2023-23415/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2023-23415/
