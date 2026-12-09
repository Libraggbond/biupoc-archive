---
title: mongoDB 存在默认口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: mongoDB
published: '2026-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7hy_zIkV9ebWTmY__2lIioehGW5hcjYgLx_gS-KoaFkwNkQDUxUt7I4l416EbrWTu4j-A2VNZ4yM0eA
references:
- https://ddpoc.com/DVB-2026-10828.html
- https://www.cnblogs.com/LittleHann/p/6252421.html
- https://cloud.tencent.com/developer/article/1727227
- https://blog.csdn.net/qq_44108455/article/details/107730795
- https://www.alibabacloud.com/help/zh/cloud-firewall/cloudfirewall/use-cases/best-practices-to-defend-against-unauthorized-access-to-a-mongodb-database
- https://comate.baidu.com/zh/page/i03l71rh6ca
- https://www.cnblogs.com/lzkalislw/p/15991123.html
- https://developer.aliyun.com/ask/209924
- https://help.aliyun.com/zh/cloud-firewall/cloudfirewall/use-cases/best-practices-to-defend-against-unauthorized-access-to-a-mongodb-database
- https://www.lateresonance.com/index.php/archives/16/
---

# mongoDB 存在默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7hy_zIkV9ebWTmY__2lIioehGW5hcjYgLx_gS-KoaFkwNkQDUxUt7I4l416EbrWTu4j-A2VNZ4yM0eA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：mongoDB
- **收录日期**：2026-02-09
- **PoC 状态**：Not yet public

## 描述

mongoDB 存在默认口令漏洞，攻击者可以利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10828.html
- https://www.cnblogs.com/LittleHann/p/6252421.html
- https://cloud.tencent.com/developer/article/1727227
- https://blog.csdn.net/qq_44108455/article/details/107730795
- https://www.alibabacloud.com/help/zh/cloud-firewall/cloudfirewall/use-cases/best-practices-to-defend-against-unauthorized-access-to-a-mongodb-database
- https://comate.baidu.com/zh/page/i03l71rh6ca
- https://www.cnblogs.com/lzkalislw/p/15991123.html
- https://developer.aliyun.com/ask/209924
- https://help.aliyun.com/zh/cloud-firewall/cloudfirewall/use-cases/best-practices-to-defend-against-unauthorized-access-to-a-mongodb-database
- https://www.lateresonance.com/index.php/archives/16/
