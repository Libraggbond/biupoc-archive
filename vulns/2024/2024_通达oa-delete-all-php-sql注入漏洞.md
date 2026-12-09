---
title: 通达OA delete_all.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2024-12-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xl4JAoGPy2SNB_O02Y4qQBOYgPdxF6-mqbWeZ2myz2wQJ-XwIHb3zPyWiriDdUYW5N2v1nTvD1bCd7nUF4PEmMkP
references:
- https://www.secevery.com/toBugInfo?id=1863522221882654722
- https://zone.ci/aliyun/ali_nvd/305349.html
- https://cve.imfht.com/detail/CVE-2023-7022
- https://avd.aliyun.com/product?prod=office_anywhere_2017
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
---

# 通达OA delete_all.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xl4JAoGPy2SNB_O02Y4qQBOYgPdxF6-mqbWeZ2myz2wQJ-XwIHb3zPyWiriDdUYW5N2v1nTvD1bCd7nUF4PEmMkP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2024-12-02
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1863522221882654722
- https://zone.ci/aliyun/ali_nvd/305349.html
- https://cve.imfht.com/detail/CVE-2023-7022
- https://avd.aliyun.com/product?prod=office_anywhere_2017
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
