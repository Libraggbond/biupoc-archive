---
title: 'xiruanyun-xms-detect: 西软云XMS'
cve: ''
severity: 低危
type: ''
vendor: ''
product: xiruanyun-xms-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/xiruanyun-xms-detect.yaml
biupoc_url: https://poc.biu.life/ti/1U6QUcepZMpjuKGsf48eAerGlLExmReBu3Z3pnk7pk0ynKYLEAjqft50WKR87MimU9k01r1v2Cxqfqk
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-operate%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6309.html
- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://www.yingjikeji.cn/sys-nd/690.html
- https://cn-sec.com/archives/2351152.html
- https://faqonline.foxhis.com/docs/sales
- https://cn-sec.com/archives/2665897.html
- https://www.cnblogs.com/Domren/articles/18801804
- https://gitee.com/hxyue/POC1/blob/main/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
---

# xiruanyun-xms-detect: 西软云XMS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1U6QUcepZMpjuKGsf48eAerGlLExmReBu3Z3pnk7pk0ynKYLEAjqft50WKR87MimU9k01r1v2Cxqfqk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xiruanyun-xms-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

西软云XMS /fox-invoker/FoxLookupInvoker接口处存在反序列化漏洞，未经身份认证的攻击者可利用此漏洞执行任意代码，获取服务器权限。fofa: app="shiji-西软云XMS"

## PoC

```yaml
id: xiruanyun-xms-detect

info:
  name: 西软云XMS
  author: zan8in
  severity: info
  description: |-
    西软云XMS /fox-invoker/FoxLookupInvoker接口处存在反序列化漏洞，未经身份认证的攻击者可利用此漏洞执行任意代码，获取服务器权限。
    fofa: app="shiji-西软云XMS"
  tags: xiranyun,xxe,shiji
  created: 2025/07/03

rules:
  r0:
    request:
      method: GET
      path: /WebXMS
      follow_redirects: true
    expression: response.status == 200 && response.body.ibcontains(b'<title>西软云XMS</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_xiruanyun-xms-detect-西软云xms.yaml`](../../pocs/2025/2025_xiruanyun-xms-detect-西软云xms.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/xiruanyun-xms-detect.yaml
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-operate%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6309.html
- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://www.yingjikeji.cn/sys-nd/690.html
- https://cn-sec.com/archives/2351152.html
- https://faqonline.foxhis.com/docs/sales
- https://cn-sec.com/archives/2665897.html
- https://www.cnblogs.com/Domren/articles/18801804
- https://gitee.com/hxyue/POC1/blob/main/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
