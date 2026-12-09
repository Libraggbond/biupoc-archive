---
title: 用友NC ActionServlet 接口存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 用友
product: 用友NC
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pmJlOeXiqCXU8A2tlQGRzRzupMz2shR8KHeo0lyQROhJVnA5i9FN6Q3vUHPRodo531o2grbolqBLo8vyTsS2ib3xLinPiCTCtVIs550eexA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-ActionServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://github.com/zan8in/wy876-POC
- https://bbs.decoyit.com/thread-587-1-1.html
- https://www.ddpoc.com/DVB-2023-4018.html
- https://www.cnblogs.com/pursue-security/p/17685157.html
- https://zone.huoxian.cn/d/194-nc
- https://s4e.io/tools/yonyou-ufida-nc-information-disclosure
- https://github.com/Nriver/wy876-POC
- https://qkl.seebug.org/vuldb/ssvid-93332
---

# 用友NC ActionServlet 接口存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pmJlOeXiqCXU8A2tlQGRzRzupMz2shR8KHeo0lyQROhJVnA5i9FN6Q3vUHPRodo531o2grbolqBLo8vyTsS2ib3xLinPiCTCtVIs550eexA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：用友NC
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

可用友NC-IUFO报表系统是用友软件股份有限公司为企业研发一款全方位的企业级数据一体化应用系统。 用友NC-IUFO报表系统存在信息泄露及任意文件上传漏洞，允许攻击者利用此漏洞获取敏刚信息，并任意上传文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-ActionServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://github.com/zan8in/wy876-POC
- https://bbs.decoyit.com/thread-587-1-1.html
- https://www.ddpoc.com/DVB-2023-4018.html
- https://www.cnblogs.com/pursue-security/p/17685157.html
- https://zone.huoxian.cn/d/194-nc
- https://s4e.io/tools/yonyou-ufida-nc-information-disclosure
- https://github.com/Nriver/wy876-POC
- https://qkl.seebug.org/vuldb/ssvid-93332
