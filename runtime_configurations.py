from airflow.sdk import dag, task, Param

@dag(
    params={
        'environment': Param(
            True,
            type='boolean',
            title="Use Dev Environment",
            description="More context!"
        ),
        'date-filter': Param(
            '2026-01-01T00:00:00+00:00',
            type='string',
            format='date-time'
        ),
        'dropdown': Param(
            1,
            type='integer',
            enum=list(range(5))
        )
    }
)
def runtime_configurations():

    @task
    def task_1(ds, params):

        print(ds)
        print(params)

    task_1()

runtime_configurations()