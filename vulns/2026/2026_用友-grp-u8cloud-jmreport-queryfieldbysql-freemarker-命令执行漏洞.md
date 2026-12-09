---
title: 用友 GRP-U8Cloud /jmreport/queryFieldBySql Freemarker 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6yzBlesMtCyTpUjtXgj1ZynamN_zrP9-qjdfG-q_s14vNDL-AprBrNNx_slzU6QiEplTXPsWxx0PRHdLg5HbG7aUuoSU-HfwKofdaUtcl0-GvVedJH05NTlJikAlRYAD9WzZ3sM
references:
- https://www.cnblogs.com/pa0fu/p/18262235
- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://cn-sec.com/archives/2062487.html
- https://stack.chaitin.com/techblog/index?page=4
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
- https://wenku.csdn.net/answer/1eiofsc13n
- https://download.xray.cool/vul/453vul.pdf
---

# 用友 GRP-U8Cloud /jmreport/queryFieldBySql Freemarker 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6yzBlesMtCyTpUjtXgj1ZynamN_zrP9-qjdfG-q_s14vNDL-AprBrNNx_slzU6QiEplTXPsWxx0PRHdLg5HbG7aUuoSU-HfwKofdaUtcl0-GvVedJH05NTlJikAlRYAD9WzZ3sM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

用友 GRP-U8Cloud 高校内控管理系统是用友网络科技股份有限公司面向高校及行政事业单位推出的内控与财务一体化管理平台。该系统涵盖预算管理、收支管理、政府采购、资产管理、建设项目管理、合同管理等核心内控业务模块，广泛应用于高校、职业院校及行政事业单位的财务信息化建设。用友 GRP-U8Cloud /jmreport/queryFieldBySql 接口存在 Freemarker 模板注入漏洞，攻击者可通过构造恶意请求在目标服务器上执行任意系统命令，获取服务器控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pa0fu/p/18262235
- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://cn-sec.com/archives/2062487.html
- https://stack.chaitin.com/techblog/index?page=4
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
- https://wenku.csdn.net/answer/1eiofsc13n
- https://download.xray.cool/vul/453vul.pdf
