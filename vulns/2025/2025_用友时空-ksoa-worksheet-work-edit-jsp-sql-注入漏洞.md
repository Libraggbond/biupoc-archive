---
title: 用友时空-KSOA /worksheet/work_edit.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友时空
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Aw_JIe3tbrVn6IWh1yANxoQfAWlX5hgK9nlITw7P6HRLaabH-WsZjaSDTbXiAlRQsl08px15sa8Hc9L_kYh72U2W-xScZXeD9zPnvbpkj2bcKg
references:
- https://www.nsfocus.net/vulndb/134308
- https://cve.imfht.com/detail/CVE-2025-15436
- https://cve.scap.org.cn/vulnerability/VHN-343824
- https://cve.imfht.com/detail/CVE-2025-15436?lang=en
- https://github.com/master-abc/cve/blob/main/Yonyou%20Space-Time%20Enterprise%20Information%20Integration%20KSOA%20Platformworksheetagent_worksadd.jsp%20SQL%20injection.md
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友时空-KSOA /worksheet/work_edit.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Aw_JIe3tbrVn6IWh1yANxoQfAWlX5hgK9nlITw7P6HRLaabH-WsZjaSDTbXiAlRQsl08px15sa8Hc9L_kYh72U2W-xScZXeD9zPnvbpkj2bcKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友时空
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

用友时空-KSOA系统的work_edit.jsp页面存在SQL时间盲注漏洞，攻击者可通过构造恶意id参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/134308
- https://cve.imfht.com/detail/CVE-2025-15436
- https://cve.scap.org.cn/vulnerability/VHN-343824
- https://cve.imfht.com/detail/CVE-2025-15436?lang=en
- https://github.com/master-abc/cve/blob/main/Yonyou%20Space-Time%20Enterprise%20Information%20Integration%20KSOA%20Platformworksheetagent_worksadd.jsp%20SQL%20injection.md
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
