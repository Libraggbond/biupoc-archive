---
title: 广联达-Linkworks协同办公管理平台 /GB/LK/Document/DataExchange/DataExchange.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 广联达
product: 广联达Linkworks
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MflLoUM5oucncAW3lBjyAcLtaiRj1ZixCdJG3UHEVCcuXjOPnUO3-qSXJUNiFiA6YhPyeLVOnbCltW6h5qo2wSKWRxwAt2OZ9c9_X0QvbQQuvuJ-2sZNJJv8F1zaPo_UJzvZkvLiGBiwKQzmiMimvjxecT7Fxlw_Yyeu7A
references:
- https://www.ddpoc.com/DVB-2024-7225.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202408/t20240819_104208.html
- https://github.com/adminlove520/vulnerability/blob/main/G3-9%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-SQL.pdf
- https://cn-sec.com/archives/2547096.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25706
- https://github.com/adminlove520/vulnerability/blob/main/G3-6%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-SQL.pdf
---

# 广联达-Linkworks协同办公管理平台 /GB/LK/Document/DataExchange/DataExchange.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MflLoUM5oucncAW3lBjyAcLtaiRj1ZixCdJG3UHEVCcuXjOPnUO3-qSXJUNiFiA6YhPyeLVOnbCltW6h5qo2wSKWRxwAt2OZ9c9_X0QvbQQuvuJ-2sZNJJv8F1zaPo_UJzvZkvLiGBiwKQzmiMimvjxecT7Fxlw_Yyeu7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：广联达Linkworks
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

广联达-Linkworks协同办公管理平台是一款围绕工程项目的全生命周期,为客户提供数字化软硬件产品、解决方案的管理系统。广联达-Linkworks协同办公管理平台DataExchange.ashx接口处存在SQL注入漏洞，未经身份认证的攻击者可获取用户名密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7225.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202408/t20240819_104208.html
- https://github.com/adminlove520/vulnerability/blob/main/G3-9%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-SQL.pdf
- https://cn-sec.com/archives/2547096.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25706
- https://github.com/adminlove520/vulnerability/blob/main/G3-6%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-SQL.pdf
