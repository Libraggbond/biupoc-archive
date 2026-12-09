---
title: 蓝凌EKP系统接口sysNotifyTodoWebService存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: landray
product: 蓝凌EKP
published: '2024-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0vWAfaRfum7epnrp7348663QA7FIp2HdKVEcWDbCon0a3ldPDjINh6-FTjmyeNCqUSe7CTwMfyqMvBDGCWM1KnOBMuKgUDKGZ9B3svuo9zF5DYZ0IdrwmAG4c6u5IETbmb7jaZY
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://ddpoc.com/DVB-2024-8630.html
- https://cn-sec.com/archives/3603413.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA-EKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3hrStaffWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://cn-sec.com/archives/3746474.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3sysFormMainDataInsystemWebservice%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 蓝凌EKP系统接口sysNotifyTodoWebService存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0vWAfaRfum7epnrp7348663QA7FIp2HdKVEcWDbCon0a3ldPDjINh6-FTjmyeNCqUSe7CTwMfyqMvBDGCWM1KnOBMuKgUDKGZ9B3svuo9zF5DYZ0IdrwmAG4c6u5IETbmb7jaZY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：蓝凌EKP
- **收录日期**：2024-12-22
- **PoC 状态**：Not yet public

## 描述

蓝凌EKP系统是蓝凌公司开发的一款企业知识门户系统，主要用于帮助企业构建数字化、智能化的办公与协作平台。蓝凌EKP系统存在任意文件读取漏洞，攻击者可以获取大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://ddpoc.com/DVB-2024-8630.html
- https://cn-sec.com/archives/3603413.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA-EKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3hrStaffWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://cn-sec.com/archives/3746474.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3sysFormMainDataInsystemWebservice%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
