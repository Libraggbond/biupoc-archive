---
title: 方正全媒体采编系统 binary.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 方正
product: 方正全媒体采编系统
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BfshCBrLJVDwhX2PuJGYvNwOG7dvOg5pgxfmqFlx9sli_mcSvq8z50tAqMr8J8Dm070aRwUo-5Ymf7XiVhzyIu-sj2gJmddgUZ92f-5y0i8
references:
- https://github.com/adminlove520/pocWiki/blob/main/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2828119.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/fangzheng/fangzheng-binary-sqli.yaml
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
---

# 方正全媒体采编系统 binary.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BfshCBrLJVDwhX2PuJGYvNwOG7dvOg5pgxfmqFlx9sli_mcSvq8z50tAqMr8J8Dm070aRwUo-5Ymf7XiVhzyIu-sj2gJmddgUZ92f-5y0i8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：方正全媒体采编系统
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

方正全媒体采编系统 binary.do SQL注入漏洞。SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adminlove520/pocWiki/blob/main/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2828119.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/fangzheng/fangzheng-binary-sqli.yaml
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
