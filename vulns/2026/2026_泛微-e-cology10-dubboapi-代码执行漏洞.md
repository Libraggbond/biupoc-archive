---
title: 泛微 E-cology10 dubboApi 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,热点
vendor: 泛微
product: 泛微E-cology10 dubboApi
published: '2026-03-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EWZ47ihaBVtQ3HMaf2pHVFwddm2h-eEGTrN7BlBlaTIeF46Z7ItjEA0Pz_VR81FU-xF24oLdjtICImC3muYlpVapGuBK66_F
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%20E-Cology10%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18376077
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://cn-sec.com/archives/3084271.html
- https://qkl.seebug.org/vuldb/ssvid-99871
- https://blog.csdn.net/jingke666/article/details/141366658
- https://mvip.tophant.com/?id=106
- https://h4cker.zip/
- https://www.cmdhack.com/archives/131.html
---

# 泛微 E-cology10 dubboApi 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EWZ47ihaBVtQ3HMaf2pHVFwddm2h-eEGTrN7BlBlaTIeF46Z7ItjEA0Pz_VR81FU-xF24oLdjtICImC3muYlpVapGuBK66_F) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,热点
- **影响产品**：泛微E-cology10 dubboApi
- **收录日期**：2026-03-17
- **PoC 状态**：Not yet public

## 描述

泛微Ecology10是由上海泛微网络科技股份有限公司开发的一套企业级协同管理与办公自动化(OA)平台，是国内领先的数字化协同管理解决方案。该产品采用Java+J2EE架构，支持多组织、多账簿、多币种的复杂业务场景，涵盖协同办公、人力资源管理、财务管理、供应链管理、客户关系管理等核心模块，广泛应用于制造、能源、金融、交通、政府等国民经济重点行业。泛微Ecology10的Dubbo调试接口存在远程代码执行漏洞，攻击者可以通过该接口调用Hutool库的RuntimeUtil.execForStr方法，未经过身份验证即可在服务器上执行任意系统命令，获取服务器最高权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%20E-Cology10%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18376077
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://cn-sec.com/archives/3084271.html
- https://qkl.seebug.org/vuldb/ssvid-99871
- https://blog.csdn.net/jingke666/article/details/141366658
- https://mvip.tophant.com/?id=106
- https://h4cker.zip/
- https://www.cmdhack.com/archives/131.html
