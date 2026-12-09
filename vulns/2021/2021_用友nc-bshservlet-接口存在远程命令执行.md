---
title: 用友NC BshServlet 接口存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: 用友
product: 用友NC
published: '2021-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Shb_jldVqJp7MIIqB5O7aP4y1eyYxSle_vceb8blUF8mmmlY5Kjzh1HEaUgR36_J-lOu67_FpIx8zR2bun_5rgiVesBEHVmiyS3WUWY
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/huangyongkang666/article/details/128612035
- https://zbysec.com/?mod=news_detail&id=92
- https://cloud.tencent.cn/developer/article/1843891
- https://www.cnblogs.com/paku/p/14897850.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20bsh.servlet.BshServlet%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://avd.aliyun.com/detail?id=AVD-2022-1158606
- https://www.cnblogs.com/pursue-security/p/17685141.html
- https://jdr2021.github.io/2022/06/14/%E7%94%A8%E5%8F%8B-NC-bsh-servlet-BshServlet-RCE-%E5%88%A9%E7%94%A8%E6%96%B9%E6%B3%95/
---

# 用友NC BshServlet 接口存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Shb_jldVqJp7MIIqB5O7aP4y1eyYxSle_vceb8blUF8mmmlY5Kjzh1HEaUgR36_J-lOu67_FpIx8zR2bun_5rgiVesBEHVmiyS3WUWY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：用友NC
- **收录日期**：2021-06-03
- **PoC 状态**：Not yet public

## 描述

用友 NC 是一款大型 erp 企业管理系统与电子商务平台。5 月 27 日，CNVD 发布关于用友 NC 远程代码执行漏洞的漏洞信息，编号为 CNVD-2021-30167。随后长亭科技监测到漏洞相关利用代码在互联网上流传，经过研判确认此漏洞危害高，且利用复杂度低。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/huangyongkang666/article/details/128612035
- https://zbysec.com/?mod=news_detail&id=92
- https://cloud.tencent.cn/developer/article/1843891
- https://www.cnblogs.com/paku/p/14897850.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20bsh.servlet.BshServlet%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://avd.aliyun.com/detail?id=AVD-2022-1158606
- https://www.cnblogs.com/pursue-security/p/17685141.html
- https://jdr2021.github.io/2022/06/14/%E7%94%A8%E5%8F%8B-NC-bsh-servlet-BshServlet-RCE-%E5%88%A9%E7%94%A8%E6%96%B9%E6%B3%95/
