---
title: NetMizer 日志管理系统 /data/manage/connect.php 命令执行漏洞
cve: ''
severity: 高危
type: AI,命令执行
vendor: ''
product: NetMizer
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P4TqsXBcxM39b6bH7L9NWKQwma6aSghCgBZtoZ1AV1GRdsdcZKICSlFiiylDyw4ZD1_OfmoLpdoXxq42psm8mArtlotjA0LIzu5Cz4mng9RUTEj6_H460TfXe8x7oipjyIw
references:
- https://mrxn.net/jswz/netmizer-manage-connect-start-ifname-rce.html
- https://cn-sec.com/archives/3972780.html
- https://mrxn.net/record/202504
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/data-manage-cmd-rce.html
- https://www.cnblogs.com/Byp0ss403/p/18815150
- https://www.ctfiot.com/195667.html
---

# NetMizer 日志管理系统 /data/manage/connect.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P4TqsXBcxM39b6bH7L9NWKQwma6aSghCgBZtoZ1AV1GRdsdcZKICSlFiiylDyw4ZD1_OfmoLpdoXxq42psm8mArtlotjA0LIzu5Cz4mng9RUTEj6_H460TfXe8x7oipjyIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,命令执行
- **影响产品**：NetMizer
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统是一款专为网络流量管理和优化设计的日志记录与分析工具，能够高效采集、存储和分析网络设备及应用的日志数据。然而，该系统中的 /data/manage/connect.php 文件存在命令执行漏洞。未经身份验证的攻击者可以通过该漏洞在服务器端任意执行命令，写入后门程序，获取服务器权限，进而控制整个Web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-manage-connect-start-ifname-rce.html
- https://cn-sec.com/archives/3972780.html
- https://mrxn.net/record/202504
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/data-manage-cmd-rce.html
- https://www.cnblogs.com/Byp0ss403/p/18815150
- https://www.ctfiot.com/195667.html
