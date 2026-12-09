---
title: NetMizer 日志管理系统 /data/login/getlogin.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: NetMizer
published: '2025-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pm1MmgPU_hZxNqIu4Szf81G0ADt8YgNbvUcozc6880da6gY2BZMQNgO9Y_-cBnfOoW3XzeFSqRcTtxOKG2scczc_kwd83LF71Hku7MrW0aclI_hhA9qWjm_B2O27
references:
- https://mrxn.net/jswz/netmizer-data-login-getlogin-usersessionid-sqli.html
- https://cn-sec.com/archives/3957219.html
- https://www.ddpoc.com/DVB-2025-9060.html
- https://cn-sec.com/archives/3831201.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-46645
- https://mrxn.net/record/202504
---

# NetMizer 日志管理系统 /data/login/getlogin.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pm1MmgPU_hZxNqIu4Szf81G0ADt8YgNbvUcozc6880da6gY2BZMQNgO9Y_-cBnfOoW3XzeFSqRcTtxOKG2scczc_kwd83LF71Hku7MrW0aclI_hhA9qWjm_B2O27) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：NetMizer
- **收录日期**：2025-05-09
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统中的/data/login/getlogin.php接口处存在SQL注入漏洞，未经身份验证的攻击者可利用此漏洞获取数据库中的敏感信息，甚至可能获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-data-login-getlogin-usersessionid-sqli.html
- https://cn-sec.com/archives/3957219.html
- https://www.ddpoc.com/DVB-2025-9060.html
- https://cn-sec.com/archives/3831201.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-46645
- https://mrxn.net/record/202504
