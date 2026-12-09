---
title: Joomla Kunena 组件存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8J8yafLwJcHt502-BA5FTkDDlRTKz_FeQZMiRNEB4FhgjWQ40Go0Rby7KeU3z2y4WZflz7F6Myv-IxiOmjgY1GRCvE4-ytg
references:
- https://blog.csdn.net/2302_82243198/article/details/147473303
- https://www.secrss.com/articles/52091
- https://xdjyjszx.nepu.edu.cn/wlaqxcz/info/1005/4479.htm
- https://www.hkcert.org/tc/security-bulletin/joomla-information-disclosure-vulnerability
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-64097
- https://cxsecurity.com/issue/WLB-2014070180
- https://cve.imfht.com/detail/CVE-2012-4868?lang=en
- https://github.com/Pepelux/JoomlaScan/blob/master/db/bugs.txt
---

# Joomla Kunena 组件存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8J8yafLwJcHt502-BA5FTkDDlRTKz_FeQZMiRNEB4FhgjWQ40Go0Rby7KeU3z2y4WZflz7F6Myv-IxiOmjgY1GRCvE4-ytg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla系统Kunena插件5.1.7版本存在大量数据库文件泄露 攻击者在未授权的情况下，通过访问/mysql/目录下的sql文件，即可看到网站所执行的sql语句，造成严重信息泄露，危害网站安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/2302_82243198/article/details/147473303
- https://www.secrss.com/articles/52091
- https://xdjyjszx.nepu.edu.cn/wlaqxcz/info/1005/4479.htm
- https://www.hkcert.org/tc/security-bulletin/joomla-information-disclosure-vulnerability
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-64097
- https://cxsecurity.com/issue/WLB-2014070180
- https://cve.imfht.com/detail/CVE-2012-4868?lang=en
- https://github.com/Pepelux/JoomlaScan/blob/master/db/bugs.txt
