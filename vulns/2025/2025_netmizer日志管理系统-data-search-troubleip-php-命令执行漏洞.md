---
title: NetMizer日志管理系统 /data/search/troubleip.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: NetMizer
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mjh2k5ibV2ASx5wILUnXGTwKGytWsZU0KfuAOvNdInJhc9JnPjbDy2Ho__dA4mBXDGfgnqvzW6a7iuOb-BryB5yIC3plYwna208WfrvmZ-AuzdYkhNa8JusNg0vdB09v_2op
references:
- https://mrxn.net/jswz/netmizer-search-troubleip-appname-rce.html
- https://www.secevery.com/toBugInfo?id=1917125475761438721
- https://mrxn.net/record/202504
- https://cn-sec.com/archives/4014169.html
- https://sxksec.cn/2025/05/28/lou-dong-zhi-shi-ku/netmizer-liu-liang-guan-li-xi-tong-troubleip-php-yuan-cheng-dai-ma-zhi-xing/
---

# NetMizer日志管理系统 /data/search/troubleip.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mjh2k5ibV2ASx5wILUnXGTwKGytWsZU0KfuAOvNdInJhc9JnPjbDy2Ho__dA4mBXDGfgnqvzW6a7iuOb-BryB5yIC3plYwna208WfrvmZ-AuzdYkhNa8JusNg0vdB09v_2op) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：NetMizer
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统是一款专为网络流量管理和优化设计的日志记录与分析工具，能够高效采集、存储和分析网络设备及应用的日志数据。然而，该系统中的&nbsp;/data/search/troubleip.php&nbsp;文件存在命令执行漏洞。未经身份验证的攻击者可以通过该漏洞在服务器端任意执行命令，写入后门程序，获取服务器权限，进而控制整个Web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-search-troubleip-appname-rce.html
- https://www.secevery.com/toBugInfo?id=1917125475761438721
- https://mrxn.net/record/202504
- https://cn-sec.com/archives/4014169.html
- https://sxksec.cn/2025/05/28/lou-dong-zhi-shi-ku/netmizer-liu-liang-guan-li-xi-tong-troubleip-php-yuan-cheng-dai-ma-zhi-xing/
