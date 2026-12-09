---
title: 蓝凌OA /sys/webservice/loginWebserviceService 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 蓝凌
product: 蓝凌OA
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B6oOah_3fRg7EHym3GCW2UqOB2USBCX1ild3iwEHJKfx54NOk4RkTqubiw1v8Ug1p1EdviUzAjkGskH1Oz7uwrWxjwp7MzxB4mU3Su4-Epg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://ddpoc.com/DVB-2024-8587.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3sysFormMainDataInsystemWebservice%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3603413.html
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://www.cnblogs.com/lovesaber157/p/18531651
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
---

# 蓝凌OA /sys/webservice/loginWebserviceService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B6oOah_3fRg7EHym3GCW2UqOB2USBCX1ild3iwEHJKfx54NOk4RkTqubiw1v8Ug1p1EdviUzAjkGskH1Oz7uwrWxjwp7MzxB4mU3Su4-Epg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：蓝凌OA
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

蓝凌OA 由深圳市蓝凌软件股份有限公司自主研发，是一款全程在线数字化OA，应用于大中型企业在线化办公。 包含流程管理、知识管理、会议管理、公文管理、任务管理及督办管理等100个功能模块。&nbsp;/sys/webservice/loginWebserviceService 接口处存在任意文件读取，会导致系统上面的关键配置文件泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://ddpoc.com/DVB-2024-8587.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3sysFormMainDataInsystemWebservice%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3603413.html
- https://mrxn.net/jswz/landray-ekp-sys-webservice-sqli.html
- https://www.cnblogs.com/lovesaber157/p/18531651
- https://developer.volcengine.com/articles/7381543614968496138
- https://zhuanlan.zhihu.com/p/637421624
