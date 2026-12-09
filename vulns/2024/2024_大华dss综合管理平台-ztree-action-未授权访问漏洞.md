---
title: 大华DSS综合管理平台 ztree.action 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: 大华
product: 大华DSS综合管理平台
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PxNpiaSwmUAtbo3FvbDCDtWjb6WRDZnEdgKTct5uFVV8qB6f21bRUqw3U5PPuKAnmxBxSeQHfMjbrfo3INd1K0d7e1xfP6uVet95OHEL0cUZu3K3vPocRDQ
references:
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0user_getUserInfoByUserName.action%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E8%AF%BB%E5%8F%96.md
- https://www.cnblogs.com/icssec/articles/18001716
- https://stack.chaitin.com/vuldb/detail/592572e6-12d4-465c-ab45-b171b1d1b31d
- https://blog.csdn.net/fushuang333/article/details/135536715
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61986
- https://cn-sec.com/archives/2904096.html
- https://www.cnblogs.com/fuchangjiang/p/17676995.html
- https://blog.csdn.net/gavinxiong/article/details/151797420
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
---

# 大华DSS综合管理平台 ztree.action 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PxNpiaSwmUAtbo3FvbDCDtWjb6WRDZnEdgKTct5uFVV8qB6f21bRUqw3U5PPuKAnmxBxSeQHfMjbrfo3INd1K0d7e1xfP6uVet95OHEL0cUZu3K3vPocRDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

未授权访问漏洞是指攻击者未经过身份验证或绕过身份验证机制，就能够访问系统资源或执行敏感操作的安全漏洞。这种漏洞可能导致敏感信息泄露、数据篡改、服务中断等严重后果，给系统安全性带来极大威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0user_getUserInfoByUserName.action%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E8%AF%BB%E5%8F%96.md
- https://www.cnblogs.com/icssec/articles/18001716
- https://stack.chaitin.com/vuldb/detail/592572e6-12d4-465c-ab45-b171b1d1b31d
- https://blog.csdn.net/fushuang333/article/details/135536715
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-61986
- https://cn-sec.com/archives/2904096.html
- https://www.cnblogs.com/fuchangjiang/p/17676995.html
- https://blog.csdn.net/gavinxiong/article/details/151797420
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
