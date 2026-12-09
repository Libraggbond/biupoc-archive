---
title: 宏景人力资源信息管理系统 DigestDownLoad SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2025-06-17 18:18:50'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sy2s0glYk5OzD2A1o1W_JwcT_rJJfZuKG8bU0_o1du73Kh01cr2fFmyrYzjDaBPJRxuja-pOgW-dslVE2o3PU04BA5woorCTHazdSPqu3tSGroSKx_ifQkrevSV1wA
references:
- https://mrxn.net/jswz/hjsoft-DigestDownLoad-sqli.html
- https://www.secevery.com/toBugInfo?id=1934933837777518594
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3LoadOtherTreeServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://www.secrss.com/articles/54590
- https://cn-sec.com/archives/2381335.html
- https://itec.tsyzh.edu.cn/info/1005/1095.htm
---

# 宏景人力资源信息管理系统 DigestDownLoad SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sy2s0glYk5OzD2A1o1W_JwcT_rJJfZuKG8bU0_o1du73Kh01cr2fFmyrYzjDaBPJRxuja-pOgW-dslVE2o3PU04BA5woorCTHazdSPqu3tSGroSKx_ifQkrevSV1wA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2025-06-17 18:18:50
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-DigestDownLoad-sqli.html
- https://www.secevery.com/toBugInfo?id=1934933837777518594
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3LoadOtherTreeServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://www.secrss.com/articles/54590
- https://cn-sec.com/archives/2381335.html
- https://itec.tsyzh.edu.cn/info/1005/1095.htm
