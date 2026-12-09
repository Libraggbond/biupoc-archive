---
title: 快云服务器助手 /FileMenu/filemana.aspx/GetDetail 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 快云服务器助手
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PRaft-LmluXBZavkddDLCth3t4-i6vsb2HkqTspm352Mm7f5Arvcds0mfiV_OkRuwTT9hlz-2Go1xgn8xCwJEx1b30wW0jLdN9vCLol_wcpZYqq_L2eAzTBIc8JM7wcdoM_MoNk
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%BF%AB%E4%BA%91/%E5%BF%AB%E4%BA%91%E6%9C%8D%E5%8A%A1%E5%99%A8%E5%8A%A9%E6%89%8BGetDetail%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/34411
- https://cn-sec.com/archives/4944987.html
- https://ddpoc.com/DVB-2024-8665.html
- https://blog.csdn.net/jd_cx/article/details/148267557
---

# 快云服务器助手 /FileMenu/filemana.aspx/GetDetail 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PRaft-LmluXBZavkddDLCth3t4-i6vsb2HkqTspm352Mm7f5Arvcds0mfiV_OkRuwTT9hlz-2Go1xgn8xCwJEx1b30wW0jLdN9vCLol_wcpZYqq_L2eAzTBIc8JM7wcdoM_MoNk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：快云服务器助手
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

快云管理助手是一款辅助管理系统、网站和数据库的程序，其/FileMenu/filemana.aspx/GetDetail存在文件读取漏洞。攻击者可以通过构造特定的请求访问服务器上的任意文件，可能导致敏感信息泄露，例如系统配置文件、用户数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%BF%AB%E4%BA%91/%E5%BF%AB%E4%BA%91%E6%9C%8D%E5%8A%A1%E5%99%A8%E5%8A%A9%E6%89%8BGetDetail%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/34411
- https://cn-sec.com/archives/4944987.html
- https://ddpoc.com/DVB-2024-8665.html
- https://blog.csdn.net/jd_cx/article/details/148267557
