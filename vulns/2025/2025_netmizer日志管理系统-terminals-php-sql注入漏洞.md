---
title: NetMizer日志管理系统 terminals.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: NetMizer
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QAuHPQxvV71nvFpQmJW157vKhyXwQLMfnsQjd0iDSoim_7Pl_ZAm1CBdo3UeTnOoCwxDyEaThPk_2Za9L8wyVAYWfvAEulMAxXkfmemM_wZLpAc
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://www.tutusec.com/1833.html
- https://wiki.shikangsi.com/post/5924/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# NetMizer日志管理系统 terminals.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QAuHPQxvV71nvFpQmJW157vKhyXwQLMfnsQjd0iDSoim_7Pl_ZAm1CBdo3UeTnOoCwxDyEaThPk_2Za9L8wyVAYWfvAEulMAxXkfmemM_wZLpAc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：NetMizer
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统是一款专为网络流量管理和优化设计的日志记录与分析工具，能够高效采集、存储和分析网络设备及应用的日志数据。然而，该系统中的/data/echart/terminals.php接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://www.tutusec.com/1833.html
- https://wiki.shikangsi.com/post/5924/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
