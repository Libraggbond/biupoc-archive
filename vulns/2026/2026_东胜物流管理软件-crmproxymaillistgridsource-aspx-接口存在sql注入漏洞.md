---
title: 东胜物流管理软件 CrmProxyMailListGridSource.aspx 接口存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流管理软件
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kRKWgGjKZC9MxatWEM8FLPKWZW1YXWuyAyzkxhPrRuZTHikl-ZcZfZV7lJiH1HCNVRD1ZYCWOtc93juoiPaXmRy0EH3m7GOQyWuD2W98nnblw3dykCFcR1WjMcvSROhKd53y4Z59-CZDgB_DD9qD
references:
- https://cn-sec.com/archives/5037987.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-CrmProxyMailListGridSource-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://mrxn.net/tag/web%E5%AE%89%E5%85%A8/page/3
- https://blog.csdn.net/jjjj1029056414/article/details/136256614
---

# 东胜物流管理软件 CrmProxyMailListGridSource.aspx 接口存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kRKWgGjKZC9MxatWEM8FLPKWZW1YXWuyAyzkxhPrRuZTHikl-ZcZfZV7lJiH1HCNVRD1ZYCWOtc93juoiPaXmRy0EH3m7GOQyWuD2W98nnblw3dykCFcR1WjMcvSROhKd53y4Z59-CZDgB_DD9qD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流管理软件
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

东胜物流管理软件 CrmProxyMailListGridSource.aspx 接口存在sql注入漏洞，未经身份验证的远程攻击者可以利用SQL注入漏洞获取数据库中的信息，甚至获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5037987.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-CrmProxyMailListGridSource-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://mrxn.net/tag/web%E5%AE%89%E5%85%A8/page/3
- https://blog.csdn.net/jjjj1029056414/article/details/136256614
