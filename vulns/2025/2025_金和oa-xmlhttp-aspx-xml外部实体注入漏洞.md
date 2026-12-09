---
title: 金和OA XmlHttp.aspx XML外部实体注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kkQ2uZWkSB1EG-5B4SqqdX3uXn8pqAaHJq-pSPqaIWKJKg13tLZ2FkBYLoTbOPh_eLY0SgfBJ3c7wqf2-JoP3QqBP3u_8wu3jYIPMg
references:
- https://mrxn.net/jswz/jhsoft-H5SiteControl-xmlhttp-xxe.html
- https://mrxn.net/jswz/jhsoft-dossier-XMLHttp-xxe.html
- https://mrxn.net/jswz/jhsoft-appraise-XmlHttp-xxe-sqli.html
- https://mrxn.net/jswz/jhsoft-Archives-XmlHttp-xxe-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/667.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://sploitus.com/exploit?id=52252B6A-1C8D-5F26-986F-73C6730A5EC8
- https://mrxn.net/jswz/jhsoft-Departments-XmlHttp-xxe.html
- https://cn-sec.com/archives/4828039.html
- https://mrxn.net/jswz/jhsoft-CrmSystemSet-XMLHttp-xxe.html
- https://bdziyi.com/author/1/page/21/?orderby=zibpay_price&tab=post&status=moderator&order=ASC&type=forum_post
---

# 金和OA XmlHttp.aspx XML外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kkQ2uZWkSB1EG-5B4SqqdX3uXn8pqAaHJq-pSPqaIWKJKg13tLZ2FkBYLoTbOPh_eLY0SgfBJ3c7wqf2-JoP3QqBP3u_8wu3jYIPMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-08-11
- **PoC 状态**：Not yet public

## 描述

金和OA C6 XmlHttp.aspx接口处存在XML实体注入漏洞，攻击者可利用XXE漏洞获取服务器敏感数据，可读取任意文件以及ssrf攻击，存在一定的安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-H5SiteControl-xmlhttp-xxe.html
- https://mrxn.net/jswz/jhsoft-dossier-XMLHttp-xxe.html
- https://mrxn.net/jswz/jhsoft-appraise-XmlHttp-xxe-sqli.html
- https://mrxn.net/jswz/jhsoft-Archives-XmlHttp-xxe-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/667.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://sploitus.com/exploit?id=52252B6A-1C8D-5F26-986F-73C6730A5EC8
- https://mrxn.net/jswz/jhsoft-Departments-XmlHttp-xxe.html
- https://cn-sec.com/archives/4828039.html
- https://mrxn.net/jswz/jhsoft-CrmSystemSet-XMLHttp-xxe.html
- https://bdziyi.com/author/1/page/21/?orderby=zibpay_price&tab=post&status=moderator&order=ASC&type=forum_post
