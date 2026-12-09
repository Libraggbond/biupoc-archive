---
title: 万能门店小程序 /api/wxapps/doPageGetFormList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 万能门店小程序
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9YJNE1EsiGiSNGMHXLQc4HZ-ivWEI6vnZONOaq6RVs5DJow_ZxEtvt2TjvGlm1pAknqWoPAbuuwE7-vVSSIO8f9ADduZGQHmeLHR5ahu3xuwLloB9TGW34IiurRrrm4
references:
- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3434398.html
- https://cn-sec.com/archives/3473233.html
- https://cn-sec.com/archives/3425031.html
- https://www.wlaqsys.com/archives/13034
- https://mrxn.net/jswz/api-wxapps-doPageGetFormCon-sqli.html
- https://github.com/Nriver/wy876-POC
- https://www.ddpoc.com/DVB-2024-8495.html
- https://cn-sec.com/archives/3870314.html
---

# 万能门店小程序 /api/wxapps/doPageGetFormList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9YJNE1EsiGiSNGMHXLQc4HZ-ivWEI6vnZONOaq6RVs5DJow_ZxEtvt2TjvGlm1pAknqWoPAbuuwE7-vVSSIO8f9ADduZGQHmeLHR5ahu3xuwLloB9TGW34IiurRrrm4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

万能门店小程序是基于ThinkPHP5框架开发的独立应用，适用于各行各业的小程序和企业门店小程序。该漏洞存在于doPageGetFormList接口中，攻击者可以通过构造恶意的SQL语句，进行数据库的任意查询，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3434398.html
- https://cn-sec.com/archives/3473233.html
- https://cn-sec.com/archives/3425031.html
- https://www.wlaqsys.com/archives/13034
- https://mrxn.net/jswz/api-wxapps-doPageGetFormCon-sqli.html
- https://github.com/Nriver/wy876-POC
- https://www.ddpoc.com/DVB-2024-8495.html
- https://cn-sec.com/archives/3870314.html
