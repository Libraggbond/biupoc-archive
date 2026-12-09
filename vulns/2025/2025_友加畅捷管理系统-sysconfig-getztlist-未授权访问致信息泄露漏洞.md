---
title: 友加畅捷管理系统 Sysconfig/GetZTList 未授权访问致信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4TisyU0zTmkvJqyFe-KmYdxjfgL3I6zcJZqz0uCj5FzoiLEkYkfb4f1aVY0HWKh9nXZX_0IcYzZsK_AgkNpDWbPfibwC1gqn2Q2Kqd0rx8kHN9VSftX1-qtXxmXWFS3_yTh5nlOxUO4hzD5L
references:
- https://mrxn.net/jswz/youjiasoft-Sysconfig-GetZTList-unauthcation.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%8B%E5%8A%A0%E7%95%85%E6%8D%B7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%8F%8B%E5%8A%A0%E7%95%85%E6%8D%B7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetZTList%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://cn-sec.com/archives/4778881.html
- https://cn-sec.com/archives/4771869.html
- https://www.ddpoc.com/DVB-2025-10446.html
- https://www.wlaqsys.com/archives/12839
- https://www.gm7.org/archives/16121
---

# 友加畅捷管理系统 Sysconfig/GetZTList 未授权访问致信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4TisyU0zTmkvJqyFe-KmYdxjfgL3I6zcJZqz0uCj5FzoiLEkYkfb4f1aVY0HWKh9nXZX_0IcYzZsK_AgkNpDWbPfibwC1gqn2Q2Kqd0rx8kHN9VSftX1-qtXxmXWFS3_yTh5nlOxUO4hzD5L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-12-10
- **PoC 状态**：Not yet public

## 描述

该系统的 Sysconfig/GetZTList接口存在未授权访问漏洞，攻击者无需任何认证即可直接访问该接口，从而获取敏感信息。此漏洞可能导致企业内部数据泄露，包括但不限于用户列表、配置信息等，对企业的运营安全和数据隐私构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-Sysconfig-GetZTList-unauthcation.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%8B%E5%8A%A0%E7%95%85%E6%8D%B7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%8F%8B%E5%8A%A0%E7%95%85%E6%8D%B7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetZTList%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://cn-sec.com/archives/4778881.html
- https://cn-sec.com/archives/4771869.html
- https://www.ddpoc.com/DVB-2025-10446.html
- https://www.wlaqsys.com/archives/12839
- https://www.gm7.org/archives/16121
