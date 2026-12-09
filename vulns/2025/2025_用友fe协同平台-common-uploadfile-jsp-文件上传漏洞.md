---
title: 用友FE协同平台 /common/uploadFile.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025,AI
vendor: 用友
product: 用友FE协同平台
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QsCrVjhUPkTUwAIpK-upEgH94FrbY9lWEr7kcvpocH-foZkdOZ8tGh0bLKzLYAGQk4FSZOkRRxObYutVWj4IOrrqhm5sxTK3ra54i-HHhpA-B8Nn3SlgAGM
references:
- https://www.oscs1024.com/hd/MPS-plcb-5td0
- http://16hangbo.com/jsrz/956.html
- https://www.6cloudtech.com/portal/article/index/id/1292.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/2284458.html
- https://github.com/SleepingBag945/dddd/releases
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0%20templateOfTaohong_manager.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/pursue-security/p/17684989.html
---

# 用友FE协同平台 /common/uploadFile.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QsCrVjhUPkTUwAIpK-upEgH94FrbY9lWEr7kcvpocH-foZkdOZ8tGh0bLKzLYAGQk4FSZOkRRxObYutVWj4IOrrqhm5sxTK3ra54i-HHhpA-B8Nn3SlgAGM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025,AI
- **影响产品**：用友FE协同平台
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

用友FE协同平台是一款企业级协同办公平台，提供高效的企业内部沟通与协作功能。平台的 /common/uploadFile.jsp 接口存在文件上传漏洞，攻击者可通过该漏洞上传恶意文件至服务器，可能导致远程代码执行或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oscs1024.com/hd/MPS-plcb-5td0
- http://16hangbo.com/jsrz/956.html
- https://www.6cloudtech.com/portal/article/index/id/1292.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/2284458.html
- https://github.com/SleepingBag945/dddd/releases
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0%20templateOfTaohong_manager.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/pursue-security/p/17684989.html
