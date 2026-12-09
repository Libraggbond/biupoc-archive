---
title: 泛微e-office SignatureDel.php sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微eoffice
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t7vIcjJkN60i_tAOA6BO2r6Hruh31IdFIZ6kq5PJeQG_MQdzZeIM07UDEioL2konoB8B_UW0dawt3BHl1hZkCNEA06suC2IiPts
references:
- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://www.wlaqsys.com/archives/12985
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
---

# 泛微e-office SignatureDel.php sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t7vIcjJkN60i_tAOA6BO2r6Hruh31IdFIZ6kq5PJeQG_MQdzZeIM07UDEioL2konoB8B_UW0dawt3BHl1hZkCNEA06suC2IiPts) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微eoffice
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

泛微e-office SignatureDel.php 接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://www.wlaqsys.com/archives/12985
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
