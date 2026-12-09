---
title: 'github-workflows-disclosure: Github Workflow Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: github-workflows-disclosure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/github-workflows-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/mkcloOYULmwTnaSYTjZmrnPfTnTarg6nn_54sgZ_YQA-bpB2eoIMHQL47za79k9tgUlcbhOFQNMqZ8gp_4xA
references:
- https://www.akto.io/test/github-workflow-disclosure
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0042/
- https://github.com/projectdiscovery/nuclei/issues/1787
- https://github.com/shubham-rooter/Nuclei-custom-templates/blob/main/github-workflows-disclosure.yaml
- https://docs.github.com/en/actions/reference/security/secure-use
- https://www.securityweek.com/github-workflows-attack-affects-hundreds-of-repos-thousands-of-secrets/
- https://blog.gitguardian.com/ghostaction-campaign-3-325-secrets-stolen/
- https://github.blog/security/application-security/how-to-secure-your-github-actions-workflows-with-codeql/
- https://www.stepsecurity.io/blog/github-actions-security-best-practices
- https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities
- https://notifications.qualys.com/notifications/2025/09/30/web-application-detections-published-in-september-2025
---

# github-workflows-disclosure: Github Workflow Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mkcloOYULmwTnaSYTjZmrnPfTnTarg6nn_54sgZ_YQA-bpB2eoIMHQL47za79k9tgUlcbhOFQNMqZ8gp_4xA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：github-workflows-disclosure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Github Workflow was exposed.

## PoC

```yaml
id: github-workflows-disclosure

info:
  name: Github Workflow Disclosure
  author: dhiyaneshDk,geeknik
  severity: medium
  description: Github Workflow was exposed.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/github-workflows-disclosure.json
  metadata:
    max-request: 27
  tags: exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/.github/workflows/ci.yml"
        - "/.github/workflows/ci.yaml"
        - "/.github/workflows/CI.yml"
        - "/.github/workflows/main.yml"
        - "/.github/workflows/main.yaml"
        - "/.github/workflows/build.yml"
        - "/.github/workflows/build.yaml"
        - "/.github/workflows/test.yml"
        - "/.github/workflows/test.yaml"
        - "/.github/workflows/tests.yml"
        - "/.github/workflows/tests.yaml"
        - "/.github/workflows/release.yml"
        - "/.github/workflows/publish.yml"
        - "/.github/workflows/deploy.yml"
        - "/.github/workflows/push.yml"
        - "/.github/workflows/lint.yml"
        - "/.github/workflows/coverage.yml"
        - "/.github/workflows/release.yaml"
        - "/.github/workflows/pr.yml"
        - "/.github/workflows/automerge.yml"
        - "/.github/workflows/docker.yml"
        - "/.github/workflows/ci-generated.yml"
        - "/.github/workflows/ci-push.yml"
        - "/.github/workflows/ci-daily.yml"
        - "/.github/workflows/ci-issues.yml"
        - "/.github/workflows/smoosh-status.yml"
        - "/.github/workflows/snyk.yml"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - "(?m)^\\s*\"?on\"?:"
          - "(?m)^\\s*\"?jobs\"?:"
          - "(?m)^\\s*\"?steps\"?:"
          - "(?m)^\\s*- \"?uses\"?:"
        part: body
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bca751edcecee0ce4b095959a8f7cf35ec6ee77d1de885cd1033b8fd823a85ef02205b30ef2fdda69ebc9d7874120275a1e6f30587efb2ad3d21877396aa813ba5cb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-workflows-disclosure-github-workflow-disclosure.yaml`](../../pocs/2025/2025_github-workflows-disclosure-github-workflow-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/github-workflows-disclosure.yaml
- https://www.akto.io/test/github-workflow-disclosure
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0042/
- https://github.com/projectdiscovery/nuclei/issues/1787
- https://github.com/shubham-rooter/Nuclei-custom-templates/blob/main/github-workflows-disclosure.yaml
- https://docs.github.com/en/actions/reference/security/secure-use
- https://www.securityweek.com/github-workflows-attack-affects-hundreds-of-repos-thousands-of-secrets/
- https://blog.gitguardian.com/ghostaction-campaign-3-325-secrets-stolen/
- https://github.blog/security/application-security/how-to-secure-your-github-actions-workflows-with-codeql/
- https://www.stepsecurity.io/blog/github-actions-security-best-practices
- https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities
- https://notifications.qualys.com/notifications/2025/09/30/web-application-detections-published-in-september-2025
