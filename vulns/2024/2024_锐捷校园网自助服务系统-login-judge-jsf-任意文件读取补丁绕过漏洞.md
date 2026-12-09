---
title: 锐捷校园网自助服务系统 login_judge.jsf 任意文件读取补丁绕过漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷校园网自助服务系统
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HrA6dX6KrK2yTuGlgDuEqGO27Ct0twSM2D4WdGl-yVaDcRqzMqh2NCkYbg9EeN_JbMKn93x-hZyFcb5pn34r1qPOVWkv5xF9ChZ1UZKTdzbqpQ2fgVS5aPgBnupTc24O59FHwmQYs1Rk_SyeYt_ave0
references:
- https://cn-sec.com/archives/2844686.html
- https://cn-sec.com/archives/3320234.html
- https://cn-sec.com/archives/2831133.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Flogin_judge.jsf%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E8%A1%A5%E4%B8%81%E7%BB%95%E8%BF%87.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F-login_judge.jsf-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145830071
- https://blog.csdn.net/2202_75337448/category_12824260.html
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/93375
- https://www.ruijie.com.cn/gy/xw-aqtg/93438
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F%20login_judge.jsf%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/weixin_73898640/article/details/141716018
- https://gravity.vd.wiki/list/?page=11
- https://github.com/Threekiii/Awesome-POC
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/ruijie/ruijie-campus-selfservice-login-judge-file-read.yaml
---

# 锐捷校园网自助服务系统 login_judge.jsf 任意文件读取补丁绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HrA6dX6KrK2yTuGlgDuEqGO27Ct0twSM2D4WdGl-yVaDcRqzMqh2NCkYbg9EeN_JbMKn93x-hZyFcb5pn34r1qPOVWkv5xF9ChZ1UZKTdzbqpQ2fgVS5aPgBnupTc24O59FHwmQYs1Rk_SyeYt_ave0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷校园网自助服务系统
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2844686.html
- https://cn-sec.com/archives/3320234.html
- https://cn-sec.com/archives/2831133.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Flogin_judge.jsf%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E8%A1%A5%E4%B8%81%E7%BB%95%E8%BF%87.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F-login_judge.jsf-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145830071
- https://blog.csdn.net/2202_75337448/category_12824260.html
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/93375
- https://www.ruijie.com.cn/gy/xw-aqtg/93438
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20%E6%A0%A1%E5%9B%AD%E7%BD%91%E8%87%AA%E5%8A%A9%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F%20login_judge.jsf%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/weixin_73898640/article/details/141716018
- https://gravity.vd.wiki/list/?page=11
- https://github.com/Threekiii/Awesome-POC
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/ruijie/ruijie-campus-selfservice-login-judge-file-read.yaml
