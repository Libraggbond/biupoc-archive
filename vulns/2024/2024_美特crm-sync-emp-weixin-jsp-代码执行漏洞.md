---
title: 美特CRM /sync_emp_weixin.jsp 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 美特
product: 美特CRM
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xyEd5GdNqLbOaFWKmxssD5g4TAzYsxUAArd5BVRm8hQd6jn8LVGv9vfNw7Mm7i2RrRz2ps6mQI-u5gZYwSG_7ipjzdNxCaNNJxXkiQ
references: []
---

# 美特CRM /sync_emp_weixin.jsp 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xyEd5GdNqLbOaFWKmxssD5g4TAzYsxUAArd5BVRm8hQd6jn8LVGv9vfNw7Mm7i2RrRz2ps6mQI-u5gZYwSG_7ipjzdNxCaNNJxXkiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：美特CRM
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

MetaCRM是一款智能平台化CRM软件,通过提升企业管理和协同办公,全面提高企业管理水平和运营效率,帮助企业实现卓越管理。美特软件开创性地在CRM领域中引入用户级产品平台MetaCRM V5/V6，多年来一直在持续地为客户创造价值，大幅提升了用户需求满足度与使用的满意度。针对成长型企业，美特软件用先进的CRM产品与技术，开发了适合中小型企业的产品“美客宝”，以及面向云计算的在线CRM系统。美特CRM /sync_emp_weixin.jsp接口处使用存在漏洞组件，未经身份验证的远程攻击者可通过fastjson&nbsp;序列化漏洞对美特CRM发起攻击，执行任意代码并可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
