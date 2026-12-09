---
title: 万户OA /defaultroot/yzConvertFile/file2Html.controller 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造,两高一弱2025
vendor: 万户
product: 万户OA
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LcuF50W6S6j5iAVjat5-ohUk7q4T33OBZkdl5I7xlMf5azIgtBFNuxc6IPi2VY8DmceLUrvcl6GYnNfRjmFFIvCMXlO4bvfG5LOJF-THL0WtfJP9Wy4s1UkNxa2EH4n2EnIN_90wM9Y8I99TGKYTaw
references:
- https://cn-sec.com/archives/2441298.html
- https://ddpoc.com/DVB-2025-10225.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-text2Html-%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6233.html
- https://ddpoc.com/DVB-2025-10226.html
---

# 万户OA /defaultroot/yzConvertFile/file2Html.controller 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LcuF50W6S6j5iAVjat5-ohUk7q4T33OBZkdl5I7xlMf5azIgtBFNuxc6IPi2VY8DmceLUrvcl6GYnNfRjmFFIvCMXlO4bvfG5LOJF-THL0WtfJP9Wy4s1UkNxa2EH4n2EnIN_90wM9Y8I99TGKYTaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造,两高一弱2025
- **影响产品**：万户OA
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

万户OA是一款广泛应用于企业办公的协同办公系统，提供多种功能以提高工作效率。万户OA的 /defaultroot/yzConvertFile/file2Html.controller 接口存在服务器端请求伪造漏洞，攻击者可以通过该漏洞上传恶意文件（如webshell），从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2441298.html
- https://ddpoc.com/DVB-2025-10225.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-text2Html-%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6233.html
- https://ddpoc.com/DVB-2025-10226.html
