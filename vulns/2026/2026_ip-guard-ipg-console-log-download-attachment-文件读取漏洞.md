---
title: IP-guard /ipg/console/Log/download_attachment 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: IP guard
published: '2026-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0qSzoxbn1Y_bOwbPf5DQnz360w6BpcRdb_b_gLapRcYhyvggF0YktbAEVgCsHoFLHtr0NeOaklQ8eDqtya8fxmrWNGYBZwK_BIhK-7rgRbTmgVbSGIXn6IpIZw
references:
- https://www.gm7.org/archives/42525
- https://zhi.oscs1024.com/42866.html
- https://cn-sec.com/archives/2680371.html
- https://y4tacker.github.io/2024/04/17/year/2024/4/IP-Guard%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%B5%85%E6%9E%90/
- https://github.com/MD-SEC/MDPOCS
- https://ti.qianxin.com/blog/articles/Revealing-the-Tactics-of-the-LIVE-Ransomware-Exploiting-the-IP-Guard-Vulnerability-EN/
---

# IP-guard /ipg/console/Log/download_attachment 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0qSzoxbn1Y_bOwbPf5DQnz360w6BpcRdb_b_gLapRcYhyvggF0YktbAEVgCsHoFLHtr0NeOaklQ8eDqtya8fxmrWNGYBZwK_BIhK-7rgRbTmgVbSGIXn6IpIZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：IP guard
- **收录日期**：2026-02-06
- **PoC 状态**：Not yet public

## 描述

IP-guard 在 /ipg/console/Log/download_attachment 接口中存在任意文件读取漏洞。该接口对用户提交的 filename 参数缺乏有效的路径校验与访问控制，攻击者可通过构造目录遍历字符（如 ../../../../）绕过路径限制，从而读取服务器上的任意文件。例如可读取系统配置文件（如 config.ini）、系统敏感文件或应用配置文件。若接口未做严格身份验证或权限校验，则攻击者可远程发起请求获取敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/42525
- https://zhi.oscs1024.com/42866.html
- https://cn-sec.com/archives/2680371.html
- https://y4tacker.github.io/2024/04/17/year/2024/4/IP-Guard%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%B5%85%E6%9E%90/
- https://github.com/MD-SEC/MDPOCS
- https://ti.qianxin.com/blog/articles/Revealing-the-Tactics-of-the-LIVE-Ransomware-Exploiting-the-IP-Guard-Vulnerability-EN/
