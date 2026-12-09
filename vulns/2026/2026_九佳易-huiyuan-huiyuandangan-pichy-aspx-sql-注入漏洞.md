---
title: 九佳易 /HuiYuan/HuiYuanDangAn/picHY.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 九佳易
published: '2026-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ktuzkuJyDFUW1IW4we8ntrv0x1qpJcgydxsL78wjw-CQlCdYesKOokeoU-xqHFXYG3vy51JaZnT0JYt-YvED7p9PQduJ4vAFseuJ1SBmdVI
references:
- https://www.gm7.org/archives/46388
- https://www.ddpoc.com/DVB-2025-10405.html
- https://mrxn.net/jswz/a8erp-HuiYuanDangAn-picHY-sqli.html
- https://security.zone.ci/secarticles/wx/506533.html
- https://cn-sec.com/archives/5048561.html
- https://www.gm7.org/archives/54003
- https://avd.aliyun.com/detail?id=AVD-2021-899492
- https://security.zone.ci/e/tags/?tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
---

# 九佳易 /HuiYuan/HuiYuanDangAn/picHY.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ktuzkuJyDFUW1IW4we8ntrv0x1qpJcgydxsL78wjw-CQlCdYesKOokeoU-xqHFXYG3vy51JaZnT0JYt-YvED7p9PQduJ4vAFseuJ1SBmdVI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：九佳易
- **收录日期**：2026-02-28
- **PoC 状态**：Not yet public

## 描述

九佳易系统的 /HuiYuan/HuiYuanDangAn/picHY.aspx 接口存在 SQL 注入漏洞。该接口在处理 hyh 参数时未进行有效的输入校验与参数化绑定，攻击者可以通过构造恶意 SQL 查询（如注入 '-1/convert(int,(char(126)+char(78)+char(106)+char(126)))--）来执行任意数据库操作，造成信息泄露或数据库破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/46388
- https://www.ddpoc.com/DVB-2025-10405.html
- https://mrxn.net/jswz/a8erp-HuiYuanDangAn-picHY-sqli.html
- https://security.zone.ci/secarticles/wx/506533.html
- https://cn-sec.com/archives/5048561.html
- https://www.gm7.org/archives/54003
- https://avd.aliyun.com/detail?id=AVD-2021-899492
- https://security.zone.ci/e/tags/?tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
